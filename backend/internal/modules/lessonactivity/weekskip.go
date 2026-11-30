package lessonactivity

import (
	"time"

	"gorm.io/datatypes"

	"ielts-learning/backend/internal/models"
)

// WeekTestOutPassScore is the pass mark of a week's checkpoint taken before
// the week's lessons are done (Task 79, spec §2.5).
const WeekTestOutPassScore = 85

// weekOpen reports whether the week of a topic has started for the learner:
// its first lesson is open (it has progress, or the previous week is done).
func (s Service) weekOpen(userID uint, topic models.Topic, first models.Lesson, progress map[uint]models.UserLessonProgress) (bool, error) {
	if row, ok := progress[first.ID]; ok && row.Status != models.LessonStatusLocked {
		return true, nil
	}
	return s.repository.PreviousWeekDone(userID, topic)
}

// weekTestOutInfo is set for a checkpoint opened early.
func (s Service) weekTestOutInfo(userID uint, ctx lessonContext) (*WeekTestOutInfo, error) {
	if !ctx.early {
		return nil, nil
	}
	info := &WeekTestOutInfo{PassScore: WeekTestOutPassScore}
	today, found, err := s.repository.FindTodayTestOut(userID, ctx.lesson.ID, s.today())
	if err != nil {
		return nil, err
	}
	if found {
		info.TodayStatus = today.Status
	}
	return info, nil
}

// startEarlyCheckpoint records today's early attempt; a second one the same
// day is refused.
func (s Service) startEarlyCheckpoint(tx Repository, userID, lessonID uint) error {
	day := s.today()
	today, found, err := tx.FindTodayTestOut(userID, lessonID, day)
	if err != nil {
		return err
	}
	if found {
		if today.Status != models.TestOutInProgress {
			return ErrTestOutUsedToday
		}
		return nil
	}
	return tx.CreateTestOut(&models.LessonTestOut{
		UserID:          userID,
		LessonID:        lessonID,
		Day:             day,
		Status:          models.TestOutInProgress,
		ExerciseIDsJSON: datatypes.JSON("[]"),
		ResultsJSON:     datatypes.JSON("{}"),
	})
}

// finishEarlyCheckpoint closes today's early attempt and, on a pass, marks
// every lesson of the week done so the week counts as finished.
func (s Service) finishEarlyCheckpoint(tx Repository, userID uint, ctx lessonContext, score int, passed bool, now time.Time) error {
	today, found, err := tx.FindTodayTestOut(userID, ctx.lesson.ID, s.today())
	if err != nil {
		return err
	}
	if found {
		today.Score = &score
		today.FinishedAt = &now
		today.Status = models.TestOutFailed
		if passed {
			today.Status = models.TestOutPassed
		}
		if err := tx.SaveTestOut(&today); err != nil {
			return err
		}
	}
	if !passed {
		return nil
	}
	return s.completeWeek(tx, userID, ctx.lesson, score, now)
}

// completeWeek marks the required activities and the lessons of the week
// (except the checkpoint itself) completed with the checkpoint score.
// No XP: the checkpoint gives its own.
func (s Service) completeWeek(tx Repository, userID uint, checkpoint models.Lesson, score int, now time.Time) error {
	lessons, err := tx.FindTopicLessons(checkpoint.TopicID)
	if err != nil {
		return err
	}
	for _, lesson := range lessons {
		if lesson.ID == checkpoint.ID {
			continue
		}
		progress, _, err := tx.FindLessonProgressForUpdate(userID, lesson.ID)
		if err != nil {
			return err
		}
		if progress.Status == models.LessonStatusCompleted {
			continue
		}
		activities, err := tx.FindLessonActivities(lesson.ID)
		if err != nil {
			return err
		}
		for _, activity := range activities {
			if !activity.IsRequired {
				continue
			}
			row, found, err := tx.FindActivityProgressForUpdate(userID, activity.ID)
			if err != nil {
				return err
			}
			if found && hasPassed(row) {
				continue
			}
			row.UserID, row.ActivityID = userID, activity.ID
			row.Status = models.ActivityPassed
			row.PassedAt, row.LastAttemptAt = &now, &now
			activityScore := score
			row.Score = &activityScore
			if row.BestScore == nil || *row.BestScore < score {
				row.BestScore = &activityScore
			}
			if err := tx.SaveActivityProgress(&row); err != nil {
				return err
			}
		}

		lessonScore := score
		progress.UserID, progress.LessonID = userID, lesson.ID
		progress.Status = models.LessonStatusCompleted
		progress.Score = &lessonScore
		if progress.BestScore == nil || *progress.BestScore < score {
			progress.BestScore = &lessonScore
		}
		if progress.StartedAt == nil {
			progress.StartedAt = &now
		}
		progress.CompletedAt, progress.LastStudiedAt = &now, &now
		if err := tx.SaveLessonProgress(&progress); err != nil {
			return err
		}
	}
	return nil
}
