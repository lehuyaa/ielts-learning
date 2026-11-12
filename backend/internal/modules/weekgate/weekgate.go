// Package weekgate links the weeks of a course (Task 75): the first lesson of
// a CORE topic opens only once the previous topic of the same course and
// track is finished — its last lesson, the week's checkpoint, is completed.
package weekgate

import (
	"errors"
	"fmt"
	"time"

	"gorm.io/gorm"

	"ielts-learning/backend/internal/models"
)

// LockedReason is shown on a week's first lesson while the previous week is open.
const LockedReason = "Pass the previous week's checkpoint to unlock this week."

// trackTopics lists the topics of the topic's course and track in roadmap
// order (bands, then topics).
func trackTopics(db *gorm.DB, topicID uint) ([]models.Topic, int, error) {
	var topic models.Topic
	if err := db.Preload("BandLevel").Take(&topic, topicID).Error; err != nil {
		return nil, -1, fmt.Errorf("find topic: %w", err)
	}
	var topics []models.Topic
	err := db.Model(&models.Topic{}).
		Joins("JOIN band_levels bl ON bl.id = topics.band_level_id").
		Where("bl.course_id = ? AND topics.track = ?", topic.BandLevel.CourseID, topic.Track).
		Order("bl.order_index ASC, bl.id ASC, topics.order_index ASC, topics.id ASC").
		Find(&topics).Error
	if err != nil {
		return nil, -1, fmt.Errorf("find track topics: %w", err)
	}
	for i, candidate := range topics {
		if candidate.ID == topic.ID {
			return topics, i, nil
		}
	}
	return topics, -1, nil
}

func lastLesson(db *gorm.DB, topicID uint) (models.Lesson, bool, error) {
	var lesson models.Lesson
	err := db.Where("topic_id = ? AND is_published = ?", topicID, true).
		Order("order_index DESC, id DESC").Take(&lesson).Error
	if errors.Is(err, gorm.ErrRecordNotFound) {
		return lesson, false, nil
	}
	if err != nil {
		return lesson, false, fmt.Errorf("find last lesson: %w", err)
	}
	return lesson, true, nil
}

// PreviousWeekDone reports whether the topic before this one in its track is
// finished (true for the first topic and for always-unlocked tracks).
func PreviousWeekDone(db *gorm.DB, userID uint, topic models.Topic) (bool, error) {
	if topic.IsAlwaysUnlocked() {
		return true, nil
	}
	topics, index, err := trackTopics(db, topic.ID)
	if err != nil || index <= 0 {
		return true, err
	}
	for i := index - 1; i >= 0; i-- {
		last, found, err := lastLesson(db, topics[i].ID)
		if err != nil {
			return false, err
		}
		if !found {
			continue // an empty topic does not block the path
		}
		var count int64
		if err := db.Model(&models.UserLessonProgress{}).
			Where("user_id = ? AND lesson_id = ? AND status = ?", userID, last.ID, models.LessonStatusCompleted).
			Count(&count).Error; err != nil {
			return false, fmt.Errorf("find lesson progress: %w", err)
		}
		return count > 0, nil
	}
	return true, nil
}

// NextWeekFirstLesson returns the first lesson of the topic after this one in
// its track, if any.
func NextWeekFirstLesson(db *gorm.DB, topicID uint) (models.Lesson, bool, error) {
	topics, index, err := trackTopics(db, topicID)
	if err != nil || index < 0 {
		return models.Lesson{}, false, err
	}
	for _, next := range topics[index+1:] {
		var lesson models.Lesson
		err := db.Where("topic_id = ? AND is_published = ?", next.ID, true).
			Order("order_index ASC, id ASC").Take(&lesson).Error
		if errors.Is(err, gorm.ErrRecordNotFound) {
			continue
		}
		if err != nil {
			return lesson, false, fmt.Errorf("find next week lesson: %w", err)
		}
		return lesson, true, nil
	}
	return models.Lesson{}, false, nil
}

// CheckpointLessons returns which of the lessons are a week's checkpoint
// (they have a CHECKPOINT activity).
func CheckpointLessons(db *gorm.DB, lessonIDs []uint) (map[uint]bool, error) {
	result := map[uint]bool{}
	if len(lessonIDs) == 0 {
		return result, nil
	}
	var ids []uint
	if err := db.Model(&models.LessonActivity{}).
		Where("lesson_id IN ? AND type = ?", lessonIDs, models.ActivityCheckpoint).
		Distinct().Pluck("lesson_id", &ids).Error; err != nil {
		return nil, fmt.Errorf("find checkpoint lessons: %w", err)
	}
	for _, id := range ids {
		result[id] = true
	}
	return result, nil
}

// LevelLockedReason is shown when a level's first week waits for the
// previous level's final checkpoint (Task 81).
func LevelLockedReason(previous, level string) string {
	return fmt.Sprintf("Hoàn thành %s để mở %s.", previous, level)
}

// WeekLockReason says why a week's first lesson is locked: the previous
// week's checkpoint, or the previous level's final test when that week
// belongs to another level.
func WeekLockReason(db *gorm.DB, topic models.Topic) (string, error) {
	topics, index, err := trackTopics(db, topic.ID)
	if err != nil || index <= 0 {
		return LockedReason, err
	}
	previous := topics[index-1]
	if previous.BandLevelID == topics[index].BandLevelID {
		return LockedReason, nil
	}
	var bands []models.BandLevel
	if err := db.Where("id IN ?", []uint{previous.BandLevelID, topics[index].BandLevelID}).Find(&bands).Error; err != nil {
		return LockedReason, fmt.Errorf("find band levels: %w", err)
	}
	names := map[uint]string{}
	for _, band := range bands {
		names[band.ID] = band.Title
		if band.CEFRLevel != nil {
			names[band.ID] = *band.CEFRLevel
		}
	}
	return LevelLockedReason(names[previous.BandLevelID], names[topics[index].BandLevelID]), nil
}

// LevelCompletion is a CEFR level whose final checkpoint — the last lesson of
// its last week — the learner has passed (Task 86).
type LevelCompletion struct {
	BandLevelID uint
	Level       string
	Title       string
	CompletedAt time.Time
}

// levelFinalLesson is the last published lesson of the band's last CORE topic.
func levelFinalLesson(db *gorm.DB, bandLevelID uint) (models.Lesson, bool, error) {
	var topics []models.Topic
	if err := db.Where("band_level_id = ? AND track = ?", bandLevelID, models.TopicTrackCore).
		Order("order_index DESC, id DESC").Find(&topics).Error; err != nil {
		return models.Lesson{}, false, fmt.Errorf("find level weeks: %w", err)
	}
	for _, topic := range topics {
		last, found, err := lastLesson(db, topic.ID)
		if err != nil || found {
			return last, found, err
		}
	}
	return models.Lesson{}, false, nil
}

// CompletedLevel returns the CEFR level that the lesson closes when it is the
// level's final checkpoint.
func CompletedLevel(db *gorm.DB, lesson models.Lesson) (string, bool, error) {
	var topic models.Topic
	if err := db.Preload("BandLevel").Take(&topic, lesson.TopicID).Error; err != nil {
		return "", false, fmt.Errorf("find topic: %w", err)
	}
	if topic.Track != models.TopicTrackCore || topic.BandLevel.CEFRLevel == nil {
		return "", false, nil
	}
	final, found, err := levelFinalLesson(db, topic.BandLevelID)
	if err != nil || !found || final.ID != lesson.ID {
		return "", false, err
	}
	return *topic.BandLevel.CEFRLevel, true, nil
}

// LevelCompletions lists the CEFR levels of a course the learner has
// finished, in roadmap order.
func LevelCompletions(db *gorm.DB, userID, courseID uint) ([]LevelCompletion, error) {
	var bands []models.BandLevel
	if err := db.Where("course_id = ? AND cefr_level IS NOT NULL", courseID).
		Order("order_index ASC, band_score ASC, id ASC").Find(&bands).Error; err != nil {
		return nil, fmt.Errorf("find band levels: %w", err)
	}
	result := []LevelCompletion{}
	for _, band := range bands {
		final, found, err := levelFinalLesson(db, band.ID)
		if err != nil {
			return nil, err
		}
		if !found {
			continue
		}
		var progress models.UserLessonProgress
		err = db.Where("user_id = ? AND lesson_id = ? AND status = ?", userID, final.ID, models.LessonStatusCompleted).
			Take(&progress).Error
		if errors.Is(err, gorm.ErrRecordNotFound) {
			continue
		}
		if err != nil {
			return nil, fmt.Errorf("find lesson progress: %w", err)
		}
		result = append(result, LevelCompletion{
			BandLevelID: band.ID, Level: *band.CEFRLevel, Title: band.Title, CompletedAt: completedAt(progress),
		})
	}
	return result, nil
}

func completedAt(progress models.UserLessonProgress) time.Time {
	if progress.CompletedAt != nil {
		return *progress.CompletedAt
	}
	return progress.UpdatedAt
}
