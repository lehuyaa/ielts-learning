package seeds

import (
	_ "embed"
	"encoding/json"
	"errors"
	"fmt"

	"gorm.io/gorm"

	"ielts-learning/backend/internal/models"
)

// foundationA1JSON describes the A1 Foundation band level: its topics and
// lessons in study order. It is generated together with the A1 vocabulary
// import file, so topic/lesson slugs always match the Excel rows.
//
//go:embed data/foundation_a1.json
var foundationA1JSON []byte

// foundationA2JSON lists the A2 vocabulary topics and lessons (Task D11),
// generated with content/a2-vocabulary/a2_vocabulary_import.xlsx.
//
//go:embed data/foundation_a2.json
var foundationA2JSON []byte

// foundationB1JSON lists the B1 vocabulary topics and lessons (Task D26),
// generated with content/b1-vocabulary/b1_vocabulary_import.xlsx.
//
//go:embed data/foundation_b1.json
var foundationB1JSON []byte

const (
	foundationQuizQuestionsPerLesson = 5
	foundationLessonXPReward         = 30
)

type foundationFile struct {
	BandLevel struct {
		BandScore float64 `json:"bandScore"`
		CEFRLevel string  `json:"cefrLevel"`
		Title     string  `json:"title"`
	} `json:"bandLevel"`
	Topics []foundationTopic `json:"topics"`
}

type foundationTopic struct {
	Slug        string             `json:"slug"`
	Title       string             `json:"title"`
	Description string             `json:"description"`
	Icon        string             `json:"icon"`
	Emoji       string             `json:"emoji"`
	Color       string             `json:"color"`
	OrderIndex  int                `json:"orderIndex"`
	Lessons     []foundationLesson `json:"lessons"`
}

type foundationLesson struct {
	Slug       string `json:"slug"`
	Title      string `json:"title"`
	OrderIndex int    `json:"orderIndex"`
}

const (
	foundationCourseSlug = "foundation-english"
	ieltsCourseSlug      = "ielts-vocabulary-roadmap"
	// legacyA1BandScore is where Task 44 put "A1 Foundation" inside the IELTS
	// course before the CEFR course existed (Task 49 moves it).
	legacyA1BandScore = 3.0
)

// RunFoundation seeds the Foundation English (CEFR) course with its A1, A2
// and B1 levels and the A1-B1 vocabulary libraries (topics + lessons), without touching
// demo users or progress. It is idempotent: run it once before importing the
// vocabulary Excel files, and again after each import to (re)build each
// lesson's quiz from its imported words. It also moves the A1 band level created by older
// versions of this seed out of the IELTS course, keeping its IDs and progress.
func RunFoundation(db *gorm.DB) error {
	var file, a2File, b1File foundationFile
	if err := json.Unmarshal(foundationA1JSON, &file); err != nil {
		return fmt.Errorf("parse foundation data: %w", err)
	}
	if err := json.Unmarshal(foundationA2JSON, &a2File); err != nil {
		return fmt.Errorf("parse foundation A2 data: %w", err)
	}
	if err := json.Unmarshal(foundationB1JSON, &b1File); err != nil {
		return fmt.Errorf("parse foundation B1 data: %w", err)
	}

	return db.Transaction(func(tx *gorm.DB) error {
		course, err := seedFoundationCourse(tx)
		if err != nil {
			return err
		}

		band, err := seedFoundationBand(tx, course.ID, file)
		if err != nil {
			return err
		}

		a2Band, err := seedFoundationLevel(tx, course.ID, a2Level)
		if err != nil {
			return err
		}
		// B1 (Task 88): its vocabulary comes from foundation_b1.json (D26); its weeks come later (D29-D44).
		b1Band, err := seedFoundationLevel(tx, course.ID, b1Level)
		if err != nil {
			return err
		}

		lessons, err := seedFoundationTopicsAndLessons(tx, band, file.Topics)
		if err != nil {
			return err
		}
		a2Lessons, err := seedFoundationTopicsAndLessons(tx, a2Band, a2File.Topics)
		if err != nil {
			return err
		}
		lessons = append(lessons, a2Lessons...)
		b1Lessons, err := seedFoundationTopicsAndLessons(tx, b1Band, b1File.Topics)
		if err != nil {
			return err
		}
		lessons = append(lessons, b1Lessons...)

		if err := seedFoundationQuiz(tx, lessons); err != nil {
			return err
		}

		if err := updateCourseTotals(tx, course.ID); err != nil {
			return err
		}

		// The IELTS course lost the legacy A1 band, so refresh its totals too.
		var ieltsCourse models.Course
		err = tx.Where("slug = ?", ieltsCourseSlug).First(&ieltsCourse).Error
		if errors.Is(err, gorm.ErrRecordNotFound) {
			return nil
		}
		if err != nil {
			return fmt.Errorf("load IELTS course: %w", err)
		}
		return updateCourseTotals(tx, ieltsCourse.ID)
	})
}

func seedFoundationCourse(db *gorm.DB) (models.Course, error) {
	course := models.Course{
		Title:       "Foundation English",
		Description: "Lộ trình tiếng Anh nền tảng cho người đi làm mất gốc, từ A1 đến B2: từ vựng, ngữ pháp, phát âm, nghe, đọc, viết và luyện nói với AI.",
		Slug:        foundationCourseSlug,
		Kind:        models.CourseKindCEFR,
		IsPublished: true,
		OrderIndex:  2,
		BandMin:     1.0,
		BandMax:     4.0,
	}

	if err := db.Where("slug = ?", course.Slug).Assign(course).FirstOrCreate(&course).Error; err != nil {
		return models.Course{}, fmt.Errorf("seed foundation course: %w", err)
	}

	return course, nil
}

func seedFoundationBand(db *gorm.DB, courseID uint, file foundationFile) (models.BandLevel, error) {
	cefrLevel := file.BandLevel.CEFRLevel
	minScore := file.BandLevel.BandScore
	maxScore := file.BandLevel.BandScore + 0.5
	statusLabel := "Start here"

	var band models.BandLevel
	err := db.Where("course_id = ? AND cefr_level = ?", courseID, cefrLevel).First(&band).Error
	if errors.Is(err, gorm.ErrRecordNotFound) {
		err = findLegacyA1Band(db, &band)
	}
	if err != nil && !errors.Is(err, gorm.ErrRecordNotFound) {
		return models.BandLevel{}, fmt.Errorf("find foundation band: %w", err)
	}

	// Updates via a map so zero values (order_index 0 → 1 etc.) are written too.
	values := map[string]any{
		"course_id":    courseID,
		"band_score":   file.BandLevel.BandScore,
		"cefr_level":   cefrLevel,
		"min_score":    minScore,
		"max_score":    maxScore,
		"title":        file.BandLevel.Title,
		"description":  "Nền tảng tiếng Anh cho người mất gốc: giao tiếp hằng ngày, từ vựng A1 có phiên âm IPA, nghĩa tiếng Việt và câu ví dụ.",
		"status_label": statusLabel,
		"order_index":  1,
	}

	if band.ID == 0 {
		band = models.BandLevel{
			CourseID:    courseID,
			BandScore:   file.BandLevel.BandScore,
			CEFRLevel:   &cefrLevel,
			MinScore:    &minScore,
			MaxScore:    &maxScore,
			Title:       file.BandLevel.Title,
			StatusLabel: &statusLabel,
			OrderIndex:  1,
		}
		if err := db.Create(&band).Error; err != nil {
			return models.BandLevel{}, fmt.Errorf("create foundation band: %w", err)
		}
	}

	if err := db.Model(&band).Updates(values).Error; err != nil {
		return models.BandLevel{}, fmt.Errorf("update foundation band: %w", err)
	}
	if err := db.First(&band, band.ID).Error; err != nil {
		return models.BandLevel{}, fmt.Errorf("reload foundation band: %w", err)
	}

	return band, nil
}

// findLegacyA1Band finds the A1 band level that older versions of this seed
// created inside the IELTS course.
func findLegacyA1Band(db *gorm.DB, band *models.BandLevel) error {
	return db.
		Joins("JOIN courses ON courses.id = band_levels.course_id").
		Where("courses.slug = ? AND band_levels.band_score = ?", ieltsCourseSlug, legacyA1BandScore).
		First(band).Error
}

func seedFoundationTopicsAndLessons(db *gorm.DB, band models.BandLevel, topics []foundationTopic) ([]models.Lesson, error) {
	bandMin := band.BandScore
	bandMax := band.BandScore + 0.5
	timeLimit := 600

	lessons := make([]models.Lesson, 0)
	for _, seed := range topics {
		topic := models.Topic{
			BandLevelID: band.ID,
			Title:       seed.Title,
			Slug:        seed.Slug,
			Description: seed.Description,
			Icon:        seed.Icon,
			Emoji:       seed.Emoji,
			Color:       seed.Color,
			Track:       models.TopicTrackVocabulary,
			OrderIndex:  seed.OrderIndex,
		}
		if err := db.Where("band_level_id = ? AND slug = ?", band.ID, seed.Slug).Assign(topic).FirstOrCreate(&topic).Error; err != nil {
			return nil, fmt.Errorf("seed foundation topic %s: %w", seed.Slug, err)
		}

		for _, lessonData := range seed.Lessons {
			lesson := models.Lesson{
				TopicID:              topic.ID,
				Title:                lessonData.Title,
				Slug:                 lessonData.Slug,
				Description:          fmt.Sprintf("%s: %s.", seed.Title, seed.Description),
				RequiredScore:        80,
				EstimatedMinutes:     10,
				BandMin:              &bandMin,
				BandMax:              &bandMax,
				XPReward:             foundationLessonXPReward,
				QuizTimeLimitSeconds: &timeLimit,
				OrderIndex:           lessonData.OrderIndex,
				IsPublished:          true,
			}
			if err := db.Where("topic_id = ? AND slug = ?", topic.ID, lessonData.Slug).Assign(lesson).FirstOrCreate(&lesson).Error; err != nil {
				return nil, fmt.Errorf("seed foundation lesson %s: %w", lessonData.Slug, err)
			}
			lessons = append(lessons, lesson)
		}
	}

	return lessons, nil
}

// seedFoundationQuiz builds Vietnamese-meaning questions ("X nghĩa là gì?")
// from the words already imported into each lesson. Lessons without at least
// four words are skipped, so running this before the import is harmless.
func seedFoundationQuiz(db *gorm.DB, lessons []models.Lesson) error {
	for _, lesson := range lessons {
		words, err := findLessonVocabularies(db, lesson.ID)
		if err != nil {
			return fmt.Errorf("load quiz words for %s: %w", lesson.Slug, err)
		}
		if len(words) < 4 {
			continue
		}

		questionCount := minInt(foundationQuizQuestionsPerLesson, len(words))
		for questionIndex := 0; questionIndex < questionCount; questionIndex++ {
			word := words[questionIndex]
			topicID := lesson.TopicID
			vocabularyID := word.ID
			timeLimit := 45
			question := models.QuizQuestion{
				LessonID:         lesson.ID,
				TopicID:          &topicID,
				VocabularyID:     &vocabularyID,
				Type:             models.QuizQuestionMeaningChoice,
				Question:         fmt.Sprintf("\"%s\" nghĩa là gì?", word.Word),
				Explanation:      fmt.Sprintf("\"%s\" %s nghĩa là: %s. Ví dụ: %s", word.Word, word.IPA, word.MeaningVI, word.ExampleSentence),
				Points:           20,
				TimeLimitSeconds: &timeLimit,
				OrderIndex:       questionIndex + 1,
			}
			if err := db.Where("lesson_id = ? AND order_index = ?", lesson.ID, question.OrderIndex).Assign(question).FirstOrCreate(&question).Error; err != nil {
				return fmt.Errorf("seed foundation quiz question for %s: %w", word.Word, err)
			}

			// The correct answer moves between A-D so it is not always first.
			correctPosition := questionIndex % 4
			distractorOffsets := []int{1, 2, 3}
			labels := []string{"A", "B", "C", "D"}
			distractor := 0
			for position := 0; position < 4; position++ {
				content := word.MeaningVI
				isCorrect := position == correctPosition
				if !isCorrect {
					content = words[(questionIndex+distractorOffsets[distractor])%len(words)].MeaningVI
					distractor++
				}
				option := models.QuizOption{
					QuestionID: question.ID,
					Label:      labels[position],
					Content:    content,
					IsCorrect:  isCorrect,
					OrderIndex: position + 1,
				}
				if err := db.Where("question_id = ? AND order_index = ?", question.ID, option.OrderIndex).Assign(option).FirstOrCreate(&option).Error; err != nil {
					return fmt.Errorf("seed foundation quiz option for %s: %w", word.Word, err)
				}
			}
		}
	}

	return nil
}

// foundationLevel is a CEFR level after A1 (Task 81). Its weeks come from
// content bundles; its vocabulary topics from foundation_a2.json (Task D11)
// and foundation_b1.json (Task D26).
type foundationLevel struct {
	CEFR        string
	BandScore   float64
	Title       string
	Description string
	OrderIndex  int
}

var a2Level = foundationLevel{
	CEFR:        "A2",
	BandScore:   2.0,
	Title:       "A2 Elementary",
	Description: "Nói về quá khứ, kinh nghiệm và kế hoạch; xử lý 72 tình huống ở nhà, nơi làm việc và dịch vụ; nghe hội thoại tốc độ gần tự nhiên. Mở sau bài kiểm tra cuối A1.",
	OrderIndex:  2,
}

var b1Level = foundationLevel{
	CEFR:        "B1",
	BandScore:   3.0,
	Title:       "B1 Intermediate",
	Description: "Kể chuyện chi tiết, mô tả quy trình, suy đoán và nêu quan điểm có lý do; đọc bài 250-400 từ, nói 1-2 phút về một chủ đề và viết bài luận ngắn — cầu nối sang IELTS. Mở sau bài kiểm tra cuối A2.",
	OrderIndex:  3,
}

// seedFoundationLevel creates or updates one CEFR band level of the course,
// matched by its CEFR level (IDs and progress are kept).
func seedFoundationLevel(db *gorm.DB, courseID uint, level foundationLevel) (models.BandLevel, error) {
	cefr := level.CEFR
	minScore, maxScore := level.BandScore, level.BandScore+0.5
	statusLabel := "Next"
	var band models.BandLevel
	err := db.Where("course_id = ? AND cefr_level = ?", courseID, cefr).First(&band).Error
	if err != nil && !errors.Is(err, gorm.ErrRecordNotFound) {
		return band, fmt.Errorf("find %s band: %w", cefr, err)
	}
	if band.ID == 0 {
		band = models.BandLevel{
			CourseID: courseID, BandScore: level.BandScore, CEFRLevel: &cefr, MinScore: &minScore, MaxScore: &maxScore,
			Title: level.Title, Description: level.Description, StatusLabel: &statusLabel, OrderIndex: level.OrderIndex,
		}
		if err := db.Create(&band).Error; err != nil {
			return band, fmt.Errorf("create %s band: %w", cefr, err)
		}
		return band, nil
	}
	values := map[string]any{
		"band_score": level.BandScore, "min_score": minScore, "max_score": maxScore,
		"title": level.Title, "description": level.Description, "order_index": level.OrderIndex,
	}
	if err := db.Model(&band).Updates(values).Error; err != nil {
		return band, fmt.Errorf("update %s band: %w", cefr, err)
	}
	if err := db.First(&band, band.ID).Error; err != nil {
		return band, fmt.Errorf("reload %s band: %w", cefr, err)
	}
	return band, nil
}
