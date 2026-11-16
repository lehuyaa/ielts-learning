// Package foundation summarises a learner's progress through a foundation
// level (Task 76): per-skill progress, lessons, streak and the checklist of
// docs/foundation-spec.md §1.
package foundation

import (
	"encoding/json"
	"errors"
	"fmt"
	"math"
	"strings"
	"time"

	"gorm.io/gorm"

	"ielts-learning/backend/internal/models"
	"ielts-learning/backend/internal/modules/weekgate"
	"ielts-learning/backend/internal/shared/cefr"
)

// CourseSlug is the foundation course.
const CourseSlug = "foundation-english"

var ErrLevelNotFound = errors.New("level not found")

// Targets of the A1 checklist (spec §1).
const (
	soundTarget      = 36 // of the 40 sounds, at accuracy >= soundGoodScore
	soundGoodScore   = 70
	soundMinAttempts = 3
	paragraphTarget  = 3
	scoreGood        = 70
)

// introScenarios are the role-plays of goal 1 (self, work, family, routine).
var introScenarios = []string{"a1-w1-introducing-yourself", "a1-w1-describing-your-job", "a1-w1-family", "a1-w2-daily-schedule"}

// tenseTags are the grammar points whose mistakes count as tense mistakes.
var tenseTags = map[string]bool{
	"grammar:g1-to-be": true, "grammar:g3-present-simple": true, "grammar:g4-present-continuous": true,
	"grammar:g8-past-simple": true, "grammar:g9-future": true,
	// A2 tense points (spec §2.4; slugs used by the A2 grammar bundle).
	"grammar:g15-past-continuous": true, "grammar:g16-used-to": true,
	"grammar:g17-present-perfect": true, "grammar:g18-perfect-vs-past": true, "grammar:g22-first-conditional": true,
	// B1 tense points (spec §2.6; slugs used by the B1 grammar bundle, Task D27).
	"grammar:g25-narrative-tenses": true, "grammar:g26-future-forms": true,
	"grammar:g27-present-perfect-continuous": true, "grammar:g31-second-conditional": true,
	"grammar:g36-third-conditional": true,
}

type Service struct {
	db *gorm.DB
}

func NewService(db *gorm.DB) Service {
	return Service{db: db}
}

type lessonRow struct {
	ID         uint
	Title      string
	TopicTitle string
	Status     *string
	Checkpoint bool
}

type activityRow struct {
	Type      string
	BestScore *int
	Passed    bool
}

func (s Service) Summary(userID uint, level string) (SummaryResponse, error) {
	tabs, current, err := s.levelTabs(userID)
	if err != nil {
		return SummaryResponse{}, err
	}
	level = strings.ToUpper(strings.TrimSpace(level))
	if level == "" {
		level = current
	}
	var band models.BandLevel
	err = s.db.Joins("JOIN courses c ON c.id = band_levels.course_id").
		Where("c.slug = ? AND band_levels.cefr_level = ?", CourseSlug, level).Take(&band).Error
	if errors.Is(err, gorm.ErrRecordNotFound) {
		return SummaryResponse{}, ErrLevelNotFound
	}
	if err != nil {
		return SummaryResponse{}, fmt.Errorf("find level: %w", err)
	}

	var user models.User
	if err := s.db.Select("id", "current_streak", "longest_streak").Take(&user, userID).Error; err != nil {
		return SummaryResponse{}, fmt.Errorf("find user: %w", err)
	}

	lessons, err := s.coreLessons(userID, band.ID)
	if err != nil {
		return SummaryResponse{}, err
	}
	response := SummaryResponse{Level: level, Title: band.Title, Levels: tabs,
		Streak: StreakSummary{Current: user.CurrentStreak, Longest: user.LongestStreak}}
	minutes, err := s.studyMinutes(userID, band.ID)
	if err != nil {
		return SummaryResponse{}, err
	}
	minHours, maxHours := cefr.StudyHours(level)
	response.StudyTime = StudyTime{Minutes: minutes, TargetMinHours: minHours, TargetMaxHours: maxHours}
	for _, lesson := range lessons {
		completed := lesson.Status != nil && *lesson.Status == string(models.LessonStatusCompleted)
		if lesson.Checkpoint {
			response.Lessons.CheckpointsTotal++
			if completed {
				response.Lessons.CheckpointsPassed++
			}
		} else {
			response.Lessons.Total++
			if completed {
				response.Lessons.Completed++
			}
		}
		if !completed && response.NextLesson == nil {
			response.NextLesson = &LessonLink{ID: lesson.ID, Title: lesson.Title, TopicTitle: lesson.TopicTitle}
		}
	}
	if reason, err := s.levelLockedReason(userID, band.ID); err != nil {
		return SummaryResponse{}, err
	} else if reason != "" {
		response.NextLesson, response.LockedReason = nil, &reason
	}
	// Targets follow the imported content (Task 80): 36 situations with
	// weeks 1-4, 72 once weeks 5-8 are imported.
	response.Lessons.Target = response.Lessons.Total

	skills, sounds, err := s.skills(userID, band.ID, level)
	if err != nil {
		return SummaryResponse{}, err
	}
	response.Skills = skills

	if level == "A1" || level == "A2" {
		goals, err := s.checklist(userID, level, band.ID, response.Lessons, sounds, skills)
		if err != nil {
			return SummaryResponse{}, err
		}
		response.Checklist = goals
		for _, goal := range goals {
			if goal.Done {
				response.GoalsDone++
			}
		}
	} else {
		response.Checklist = []Goal{}
	}
	return response, nil
}

func (s Service) coreLessons(userID, bandID uint) ([]lessonRow, error) {
	var rows []lessonRow
	err := s.db.Raw(`SELECT l.id, l.title, t.title AS topic_title, p.status,
			EXISTS (SELECT 1 FROM lesson_activities a WHERE a.lesson_id = l.id AND a.type = ?) AS checkpoint
		FROM lessons l
		JOIN topics t ON t.id = l.topic_id AND t.deleted_at IS NULL
		LEFT JOIN user_lesson_progresses p ON p.lesson_id = l.id AND p.user_id = ?
		WHERE t.band_level_id = ? AND t.track = ? AND l.is_published = ? AND l.deleted_at IS NULL
		ORDER BY t.order_index, t.id, l.order_index, l.id`,
		models.ActivityCheckpoint, userID, bandID, models.TopicTrackCore, true).Scan(&rows).Error
	if err != nil {
		return nil, fmt.Errorf("find lessons: %w", err)
	}
	return rows, nil
}

type soundStats struct {
	Good  int
	Total int
}

func (s Service) skills(userID, bandID uint, level string) ([]Skill, soundStats, error) {
	var skills []Skill

	// Vocabulary: words of the level's lessons.
	var vocab struct{ Total, Learned, Mastered int }
	err := s.db.Raw(`SELECT COUNT(DISTINCT lv.vocabulary_id) AS total,
			COUNT(DISTINCT CASE WHEN p.status IS NOT NULL AND p.status <> ? THEN lv.vocabulary_id END) AS learned,
			COUNT(DISTINCT CASE WHEN p.status = ? THEN lv.vocabulary_id END) AS mastered
		FROM lesson_vocabularies lv
		JOIN lessons l ON l.id = lv.lesson_id AND l.deleted_at IS NULL
		JOIN topics t ON t.id = l.topic_id AND t.deleted_at IS NULL
		LEFT JOIN user_vocabulary_progresses p ON p.vocabulary_id = lv.vocabulary_id AND p.user_id = ?
		WHERE t.band_level_id = ?`, models.VocabularyStatusNew, models.VocabularyStatusMastered, userID, bandID).Scan(&vocab).Error
	if err != nil {
		return nil, soundStats{}, fmt.Errorf("count vocabulary: %w", err)
	}
	skills = append(skills, Skill{
		Key: "VOCABULARY", Label: "Từ vựng", Value: percent(vocab.Mastered, vocab.Total), Practised: vocab.Learned > 0,
		Done: vocab.Mastered, Total: vocab.Total, Link: "/roadmap",
		Detail: fmt.Sprintf("%d/%d từ đã thuộc · %d từ đang học", vocab.Mastered, vocab.Total, vocab.Learned-vocab.Mastered),
	})

	// Grammar: mastery of the level's grammar points.
	var grammar []struct {
		Mastery   *int
		Practised bool
	}
	err = s.db.Raw(`SELECT p.mastery, p.id IS NOT NULL AS practised FROM grammar_points g
		LEFT JOIN user_grammar_progresses p ON p.grammar_point_id = g.id AND p.user_id = ?
		WHERE g.cefr_level = ? AND g.deleted_at IS NULL`, userID, level).Scan(&grammar).Error
	if err != nil {
		return nil, soundStats{}, fmt.Errorf("grammar mastery: %w", err)
	}
	sum, practised, strong := 0, 0, 0
	for _, row := range grammar {
		if row.Practised && row.Mastery != nil {
			sum += *row.Mastery
			practised++
			if *row.Mastery >= scoreGood {
				strong++
			}
		}
	}
	skills = append(skills, Skill{
		Key: "GRAMMAR", Label: "Ngữ pháp", Value: average(sum, practised), Practised: practised > 0,
		Done: strong, Total: len(grammar), Link: "/grammar",
		Detail: fmt.Sprintf("Đã luyện %d/%d điểm ngữ pháp · %d điểm thành thạo ≥ %d%%", practised, len(grammar), strong, scoreGood),
	})

	// Sounds: pronunciation accuracy of the 40 sound cards.
	var phonemes []struct {
		Accuracy *int
		Attempts *int
	}
	if err := s.db.Raw(`SELECT p.accuracy, p.attempts FROM phonemes ph
		LEFT JOIN user_phoneme_progresses p ON p.phoneme_id = ph.id AND p.user_id = ?`, userID).Scan(&phonemes).Error; err != nil {
		return nil, soundStats{}, fmt.Errorf("sound accuracy: %w", err)
	}
	sum, practised = 0, 0
	sounds := soundStats{Total: len(phonemes)}
	for _, row := range phonemes {
		if row.Accuracy == nil || row.Attempts == nil || *row.Attempts == 0 {
			continue
		}
		sum += *row.Accuracy
		practised++
		if *row.Attempts >= soundMinAttempts && *row.Accuracy >= soundGoodScore {
			sounds.Good++
		}
	}
	skills = append(skills, Skill{
		Key: "SOUNDS", Label: "Phát âm", Value: average(sum, practised), Practised: practised > 0,
		Done: sounds.Good, Total: sounds.Total, Link: "/pronunciation",
		Detail: fmt.Sprintf("Đã chấm %d/%d âm · %d âm đạt ≥ %d", practised, sounds.Total, sounds.Good, soundGoodScore),
	})

	// Listening, reading, writing, speaking: scores of the level's activities.
	var activities []activityRow
	err = s.db.Raw(`SELECT a.type, p.best_score, p.passed_at IS NOT NULL AS passed
		FROM lesson_activities a
		JOIN lessons l ON l.id = a.lesson_id AND l.is_published = ? AND l.deleted_at IS NULL
		JOIN topics t ON t.id = l.topic_id AND t.deleted_at IS NULL
		LEFT JOIN user_activity_progresses p ON p.activity_id = a.id AND p.user_id = ?
		WHERE t.band_level_id = ? AND t.track = ? AND a.status = ? AND a.type IN ?`,
		true, userID, bandID, models.TopicTrackCore, models.ContentPublished,
		[]models.ActivityType{models.ActivityListening, models.ActivityReading, models.ActivityWriting, models.ActivitySpeaking}).Scan(&activities).Error
	if err != nil {
		return nil, soundStats{}, fmt.Errorf("activity scores: %w", err)
	}
	for _, kind := range []struct{ key, label, link string }{
		{"LISTENING", "Nghe", "/roadmap"}, {"READING", "Đọc", "/roadmap"},
		{"WRITING", "Viết", "/roadmap"}, {"SPEAKING", "Nói", "/ai-conversation"},
	} {
		total, passed, attempted, scoreSum := 0, 0, 0, 0
		for _, row := range activities {
			if row.Type != kind.key {
				continue
			}
			total++
			if row.Passed {
				passed++
			}
			if row.BestScore != nil {
				attempted++
				scoreSum += *row.BestScore
			}
		}
		skills = append(skills, Skill{
			Key: kind.key, Label: kind.label, Value: average(scoreSum, attempted), Practised: attempted > 0,
			Done: passed, Total: total, Link: kind.link,
			Detail: fmt.Sprintf("Đạt %d/%d hoạt động · điểm trung bình %d", passed, total, average(scoreSum, attempted)),
		})
	}
	return skills, sounds, nil
}

func (s Service) checklist(userID uint, level string, bandID uint, lessons LessonsSummary, sounds soundStats, skills []Skill) ([]Goal, error) {
	if level == "A2" {
		return s.checklistA2(userID, bandID, lessons, skills)
	}
	// 1. Introduce yourself, work, family, routine: the matching role-plays done.
	var introDone int64
	if err := s.db.Raw(`SELECT COUNT(DISTINCT sc.slug) FROM ai_conversation_sessions se
		JOIN ai_conversation_scenarios sc ON sc.id = se.scenario_id
		WHERE se.user_id = ? AND se.status = ? AND se.task_completed = ? AND sc.slug IN ?`,
		userID, models.SessionFinished, true, introScenarios).Scan(&introDone).Error; err != nil {
		return nil, fmt.Errorf("intro role-plays: %w", err)
	}

	// 4. Understand slow speech and short texts: listening + reading activities passed.
	var comprehension Skill
	for _, skill := range skills {
		if skill.Key == "LISTENING" || skill.Key == "READING" {
			comprehension.Done += skill.Done
			comprehension.Total += skill.Total
			comprehension.Value += skill.Value
		}
	}
	comprehension.Value /= 2

	// 5. A 5-7 sentence paragraph with no tense mistakes.
	paragraphs, err := s.cleanParagraphs(userID, 5)
	if err != nil {
		return nil, err
	}

	comprehensionTarget := max(comprehension.Total, 1)
	goals := []Goal{
		{
			Key: "introduce", Title: "Giới thiệu bản thân, công việc, gia đình và thói quen hằng ngày bằng câu đơn giản",
			Done: int(introDone) >= len(introScenarios), Progress: percent(int(introDone), len(introScenarios)),
			Detail: fmt.Sprintf("Hoàn thành %d/%d hội thoại: giới thiệu bản thân, công việc, gia đình, lịch hằng ngày", introDone, len(introScenarios)),
			Hint:   "Làm hoạt động \"Nói chuyện với AI\" trong các bài này.", Link: "/ai-conversation",
		},
		{
			Key: "situations", Title: fmt.Sprintf("Xử lý %d tình huống hằng ngày (công sở, mua sắm, đi lại, sức khỏe, điện thoại, nhà cửa, giải trí)", plannedSituations(lessons.Target)),
			Done: lessons.Target > 0 && lessons.Completed >= lessons.Target, Progress: percent(lessons.Completed, lessons.Target),
			Detail: fmt.Sprintf("Đã xong %d/%d bài tình huống", lessons.Completed, lessons.Target),
			Hint:   "Học tiếp lộ trình, mỗi bài là một tình huống.", Link: "/roadmap",
		},
		{
			Key: "ipa", Title: "Đọc và phát âm bất kỳ từ nào từ IPA, kể cả âm cuối",
			Done: sounds.Good >= soundTarget, Progress: percent(sounds.Good, soundTarget),
			Detail: fmt.Sprintf("%d/%d âm đạt độ chính xác ≥ %d (cần %d)", sounds.Good, sounds.Total, soundGoodScore, soundTarget),
			Hint:   "Luyện nói trên thẻ âm và chế độ \"Nói theo\".", Link: "/pronunciation",
		},
		{
			Key: "comprehension", Title: "Hiểu lời nói chậm, rõ và văn bản ngắn (tin nhắn, thông báo, thực đơn, lịch)",
			Done:     comprehension.Total > 0 && comprehension.Done >= comprehension.Total && comprehension.Value >= scoreGood,
			Progress: percent(comprehension.Done, comprehensionTarget),
			Detail:   fmt.Sprintf("Đạt %d/%d hoạt động nghe và đọc · điểm trung bình %d", comprehension.Done, comprehension.Total, comprehension.Value),
			Hint:     "Làm hết phần Nghe và Đọc của mỗi bài.", Link: "/roadmap",
		},
		{
			Key: "writing", Title: "Viết đoạn 5-7 câu không sai thì",
			Done: paragraphs >= paragraphTarget, Progress: percent(paragraphs, paragraphTarget),
			Detail: fmt.Sprintf("%d/%d đoạn văn 5-7 câu không có lỗi thì", paragraphs, paragraphTarget),
			Hint:   "Làm hoạt động Viết trong bài học; lỗi thì là lỗi to be, hiện tại, quá khứ, tương lai.", Link: "/roadmap",
		},
	}
	return goals, nil
}

// cleanParagraphs counts completed writing submissions of minSentences+
// sentences whose first AI report found no tense mistake.
func (s Service) cleanParagraphs(userID uint, minSentences int) (int, error) {
	var rows []models.WritingSubmission
	if err := s.db.Select("id", "text", "report_json").
		Where("user_id = ? AND status = ?", userID, models.WritingCompleted).Find(&rows).Error; err != nil {
		return 0, fmt.Errorf("find writing: %w", err)
	}
	count := 0
	for _, row := range rows {
		if sentences(row.Text) < minSentences {
			continue
		}
		var report struct {
			Mistakes []struct {
				SkillTag string `json:"skillTag"`
			} `json:"mistakes"`
		}
		_ = json.Unmarshal(row.ReportJSON, &report)
		clean := true
		for _, mistake := range report.Mistakes {
			if tenseTags[mistake.SkillTag] {
				clean = false
				break
			}
		}
		if clean {
			count++
		}
	}
	return count, nil
}

func sentences(text string) int {
	count := 0
	for _, part := range strings.FieldsFunc(text, func(r rune) bool { return r == '.' || r == '!' || r == '?' }) {
		if strings.IndexFunc(part, func(r rune) bool { return r >= 'A' && r <= 'z' }) >= 0 {
			count++
		}
	}
	return count
}

func percent(done, total int) int {
	if total <= 0 {
		return 0
	}
	return min(100, int(math.Round(float64(done)*100/float64(total))))
}

func average(sum, count int) int {
	if count == 0 {
		return 0
	}
	return int(math.Round(float64(sum) / float64(count)))
}

// levelTabs lists the course's CEFR levels and picks the current one: the
// level of the learner's first unfinished situation lesson (Task 83).
func (s Service) levelTabs(userID uint) ([]LevelTab, string, error) {
	var rows []struct {
		Level   string
		Title   string
		Lessons int
		Open    int
	}
	err := s.db.Raw(`SELECT bl.cefr_level AS level, bl.title,
			COUNT(l.id) AS lessons,
			COUNT(CASE WHEN l.id IS NOT NULL AND (p.status IS NULL OR p.status <> ?) THEN 1 END) AS open
		FROM band_levels bl
		JOIN courses c ON c.id = bl.course_id
		LEFT JOIN topics t ON t.band_level_id = bl.id AND t.track = ? AND t.deleted_at IS NULL
		LEFT JOIN lessons l ON l.topic_id = t.id AND l.is_published = ? AND l.deleted_at IS NULL
		LEFT JOIN user_lesson_progresses p ON p.lesson_id = l.id AND p.user_id = ?
		WHERE c.slug = ? AND bl.cefr_level IS NOT NULL AND bl.deleted_at IS NULL
		GROUP BY bl.id, bl.cefr_level, bl.title, bl.order_index, bl.band_score
		ORDER BY bl.order_index, bl.band_score`,
		models.LessonStatusCompleted, models.TopicTrackCore, true, userID, CourseSlug).Scan(&rows).Error
	if err != nil {
		return nil, "", fmt.Errorf("find levels: %w", err)
	}
	tabs := make([]LevelTab, 0, len(rows))
	current := ""
	for _, row := range rows {
		tabs = append(tabs, LevelTab{Level: row.Level, Title: row.Title, Lessons: row.Lessons})
		if current == "" && row.Open > 0 {
			current = row.Level
		}
	}
	if current == "" && len(rows) > 0 {
		current = rows[0].Level
		for _, row := range rows {
			if row.Lessons > 0 {
				current = row.Level // every level done: the last one with lessons
			}
		}
	}
	if current == "" {
		current = "A1"
	}
	for i := range tabs {
		tabs[i].Current = tabs[i].Level == current
	}
	return tabs, current, nil
}

// studyMinutes estimates the time spent on a level (Task 83): answers in its
// lessons grouped into sittings (a gap up to 5 minutes counts as study, a
// longer gap starts a new sitting worth 1 minute), plus finished AI
// role-plays (up to 20 minutes each) and completed writings (10 minutes).
func (s Service) studyMinutes(userID, bandID uint) (int, error) {
	var times []time.Time
	err := s.db.Raw(`SELECT ans.answered_at FROM user_exercise_answers ans
		JOIN exercises e ON e.id = ans.exercise_id
		JOIN lesson_activities a ON a.id = e.activity_id
		JOIN lessons l ON l.id = a.lesson_id
		JOIN topics t ON t.id = l.topic_id
		WHERE ans.user_id = ? AND t.band_level_id = ?
		ORDER BY ans.answered_at`, userID, bandID).Scan(&times).Error
	if err != nil {
		return 0, fmt.Errorf("study time: %w", err)
	}
	seconds := sittingSeconds(times)

	var speaking struct{ Seconds float64 }
	err = s.db.Raw(`SELECT COALESCE(SUM(LEAST(TIMESTAMPDIFF(SECOND, se.started_at, se.finished_at), 1200)), 0) AS seconds
		FROM ai_conversation_sessions se
		JOIN lesson_activities a ON a.id = se.activity_id
		JOIN lessons l ON l.id = a.lesson_id
		JOIN topics t ON t.id = l.topic_id
		WHERE se.user_id = ? AND se.status = ? AND se.finished_at IS NOT NULL AND t.band_level_id = ?`,
		userID, models.SessionFinished, bandID).Scan(&speaking).Error
	if err != nil {
		return 0, fmt.Errorf("speaking time: %w", err)
	}
	var writings int64
	err = s.db.Raw(`SELECT COUNT(*) FROM writing_submissions w
		JOIN lesson_activities a ON a.id = w.activity_id
		JOIN lessons l ON l.id = a.lesson_id
		JOIN topics t ON t.id = l.topic_id
		WHERE w.user_id = ? AND w.status = ? AND t.band_level_id = ?`,
		userID, models.WritingCompleted, bandID).Scan(&writings).Error
	if err != nil {
		return 0, fmt.Errorf("writing time: %w", err)
	}
	return int(math.Round((seconds+speaking.Seconds)/60)) + int(writings)*10, nil
}

// sittingSeconds adds the gaps between answers up to 5 minutes; a longer
// gap starts a new sitting, which counts 1 minute for its first answer.
func sittingSeconds(times []time.Time) float64 {
	const maxGap = 5 * time.Minute
	total := 0.0
	for i, at := range times {
		if i == 0 || at.Sub(times[i-1]) > maxGap {
			total += 60
			continue
		}
		total += at.Sub(times[i-1]).Seconds()
	}
	return total
}

// checklistA2 is the "A2 reached" checklist of spec §1.1.
func (s Service) checklistA2(userID, bandID uint, lessons LessonsSummary, skills []Skill) ([]Goal, error) {
	roleplays := func(pattern string) (done, total int64, err error) {
		if err = s.db.Raw(`SELECT COUNT(*) FROM ai_conversation_scenarios WHERE slug LIKE ?`, pattern).
			Scan(&total).Error; err != nil {
			return
		}
		err = s.db.Raw(`SELECT COUNT(DISTINCT sc.slug) FROM ai_conversation_sessions se
			JOIN ai_conversation_scenarios sc ON sc.id = se.scenario_id
			WHERE se.user_id = ? AND se.status = ? AND se.task_completed = ? AND sc.slug LIKE ?`,
			userID, models.SessionFinished, true, pattern).Scan(&done).Error
		return
	}
	pastDone, pastTotal, err := roleplays("a2-w1-%")
	if err != nil {
		return nil, fmt.Errorf("past role-plays: %w", err)
	}
	expDone2, expTotal2, err := roleplays("a2-w2-%")
	if err != nil {
		return nil, fmt.Errorf("experience role-plays: %w", err)
	}
	expDone3, expTotal3, err := roleplays("a2-w3-%")
	if err != nil {
		return nil, fmt.Errorf("work role-plays: %w", err)
	}
	expDone, expTotal := expDone2+expDone3, expTotal2+expTotal3

	var comprehension Skill
	for _, skill := range skills {
		if skill.Key == "LISTENING" || skill.Key == "READING" {
			comprehension.Done += skill.Done
			comprehension.Total += skill.Total
			comprehension.Value += skill.Value
		}
	}
	comprehension.Value /= 2

	// Connected speech: PRONUNCIATION activities of the level passed.
	var sounds struct{ Done, Total int }
	err = s.db.Raw(`SELECT COUNT(*) AS total, COUNT(p.passed_at) AS done
		FROM lesson_activities a
		JOIN lessons l ON l.id = a.lesson_id AND l.is_published = ? AND l.deleted_at IS NULL
		JOIN topics t ON t.id = l.topic_id AND t.deleted_at IS NULL
		LEFT JOIN user_activity_progresses p ON p.activity_id = a.id AND p.user_id = ?
		WHERE t.band_level_id = ? AND t.track = ? AND a.type = ?`,
		true, userID, bandID, models.TopicTrackCore, models.ActivityPronunciation).Scan(&sounds).Error
	if err != nil {
		return nil, fmt.Errorf("connected speech: %w", err)
	}

	paragraphs, err := s.cleanParagraphs(userID, 8)
	if err != nil {
		return nil, err
	}

	target := func(total int64) int { return max(int(total), 1) }
	return []Goal{
		{
			Key: "past", Title: "Kể chuyện đã xảy ra và điều từng đúng trước đây (tuổi thơ, công việc cũ, kỳ nghỉ, sự cố nhỏ)",
			Done: pastTotal > 0 && pastDone >= pastTotal, Progress: percent(int(pastDone), target(pastTotal)),
			Detail: fmt.Sprintf("Hoàn thành %d/%d hội thoại kể chuyện của tuần 1", pastDone, pastTotal),
			Hint:   "Làm hoạt động \"Nói chuyện với AI\" ở tuần 1 A2.", Link: "/ai-conversation",
		},
		{
			Key: "experience", Title: "Nói về kinh nghiệm và tin mới (Have you ever…? I've just…), ví dụ khi phỏng vấn hoặc họp nhanh",
			Done: expTotal > 0 && expDone >= expTotal, Progress: percent(int(expDone), target(expTotal)),
			Detail: fmt.Sprintf("Hoàn thành %d/%d hội thoại của tuần 2 và 3", expDone, expTotal),
			Hint:   "Luyện nói với AI ở các bài kinh nghiệm và công việc.", Link: "/ai-conversation",
		},
		{
			Key: "situations", Title: fmt.Sprintf("Xử lý %d tình huống ở nhà, nơi làm việc, dịch vụ và đời sống, kể cả khi có sự cố", plannedSituations(lessons.Target)),
			Done: lessons.Target > 0 && lessons.Completed >= lessons.Target, Progress: percent(lessons.Completed, lessons.Target),
			Detail: fmt.Sprintf("Đã xong %d/%d bài tình huống", lessons.Completed, lessons.Target),
			Hint:   "Học tiếp lộ trình A2.", Link: "/roadmap",
		},
		{
			Key: "comprehension", Title: "Theo kịp hội thoại tốc độ gần tự nhiên (1-2 phút) và văn bản 150-250 từ",
			Done:     comprehension.Total > 0 && comprehension.Done >= comprehension.Total && comprehension.Value >= scoreGood,
			Progress: percent(comprehension.Done, max(comprehension.Total, 1)),
			Detail:   fmt.Sprintf("Đạt %d/%d hoạt động nghe và đọc · điểm trung bình %d", comprehension.Done, comprehension.Total, comprehension.Value),
			Hint:     "Làm hết phần Nghe và Đọc của mỗi bài.", Link: "/roadmap",
		},
		{
			Key: "connected-speech", Title: "Nghe ra nối âm, dạng rút gọn, từ đọc yếu và gonna / wanna",
			Done: sounds.Total > 0 && sounds.Done >= sounds.Total, Progress: percent(sounds.Done, max(sounds.Total, 1)),
			Detail: fmt.Sprintf("Đạt %d/%d hoạt động phát âm của A2", sounds.Done, sounds.Total),
			Hint:   "Làm phần Phát âm ở đầu mỗi bài A2.", Link: "/roadmap",
		},
		{
			Key: "writing", Title: "Viết email hoặc câu chuyện 8-10 câu, dùng đúng quá khứ, hiện tại hoàn thành và tương lai",
			Done: paragraphs >= paragraphTarget, Progress: percent(paragraphs, paragraphTarget),
			Detail: fmt.Sprintf("%d/%d bài viết từ 8 câu không có lỗi thì", paragraphs, paragraphTarget),
			Hint:   "Làm hoạt động Viết trong bài A2.", Link: "/roadmap",
		},
	}, nil
}

// plannedSituations is the number of situations in the goal's title: the
// published lessons, or the 72 of the syllabus while none are published.
func plannedSituations(target int) int {
	if target == 0 {
		return 72
	}
	return target
}

// levelLockedReason is why the level's first week is still closed (the
// previous level's final test is not passed), or "" when it is open or the
// level has no weeks yet (Task 88).
func (s Service) levelLockedReason(userID, bandID uint) (string, error) {
	var topic models.Topic
	err := s.db.Where("band_level_id = ? AND track = ? AND EXISTS (SELECT 1 FROM lessons l WHERE l.topic_id = topics.id AND l.is_published = ? AND l.deleted_at IS NULL)",
		bandID, models.TopicTrackCore, true).
		Order("order_index ASC, id ASC").Take(&topic).Error
	if errors.Is(err, gorm.ErrRecordNotFound) {
		return "", nil
	}
	if err != nil {
		return "", fmt.Errorf("find first week: %w", err)
	}
	open, err := weekgate.PreviousWeekDone(s.db, userID, topic)
	if err != nil || open {
		return "", err
	}
	return weekgate.WeekLockReason(s.db, topic)
}
