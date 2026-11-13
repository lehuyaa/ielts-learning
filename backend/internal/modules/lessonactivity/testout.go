package lessonactivity

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"hash/fnv"
	"strconv"

	"gorm.io/datatypes"

	"ielts-learning/backend/internal/models"
	activitymodule "ielts-learning/backend/internal/modules/activity"
	xpmodule "ielts-learning/backend/internal/modules/xp"
)

// Lesson test-out (Task 78, spec §2.5): a learner who already knows a lesson
// takes a short test drawn from its exercises; ≥ TestOutPassScore marks the
// lesson done and unlocks the next one.
const (
	TestOutItemCount = 6
	TestOutPassScore = 90
	TestOutXP        = 10
)

// Why a lesson cannot be skipped.
const (
	TestOutReasonCompleted  = "COMPLETED"
	TestOutReasonCheckpoint = "CHECKPOINT"
	TestOutReasonTooFew     = "NOT_ENOUGH_ITEMS"
)

var (
	ErrTestOutUnavailable = errors.New("this lesson cannot be skipped")
	ErrTestOutUsedToday   = errors.New("test-out already taken today")
	ErrTestOutNotFound    = errors.New("test-out not found")
	ErrTestOutFinished    = errors.New("test-out already finished")
	ErrAlreadyAnswered    = errors.New("exercise already answered")
)

// testOutPool is the exercises a test-out can use: everything that makes
// sense without the lesson around it. Listening/reading questions need
// their passage, so only items with their own audio are kept; SPEAK needs a
// recording.
func testOutPool(activities []models.LessonActivity, exercises []models.Exercise) []models.Exercise {
	typeOf := make(map[uint]models.ActivityType, len(activities))
	for _, activity := range activities {
		typeOf[activity.ID] = activity.Type
	}
	pool := make([]models.Exercise, 0, len(exercises))
	for _, exercise := range exercises {
		if exercise.Type == models.ExerciseSpeak || exercise.Type == models.ExerciseLongTurn {
			continue
		}
		switch typeOf[exercise.ActivityID] {
		case models.ActivityListening, models.ActivityReading:
			if !hasAudio(exercise.PayloadJSON) {
				continue
			}
		case models.ActivityCheckpoint:
			continue
		}
		pool = append(pool, exercise)
	}
	return pool
}

func hasAudio(payload []byte) bool {
	var fields struct {
		AudioURL string `json:"audioUrl"`
	}
	_ = json.Unmarshal(payload, &fields)
	return fields.AudioURL != ""
}

func (s Service) lessonPool(activities []models.LessonActivity) ([]models.Exercise, error) {
	ids := make([]uint, 0, len(activities))
	for _, activity := range activities {
		ids = append(ids, activity.ID)
	}
	exercises, err := s.repository.FindExercisesOfActivities(ids)
	if err != nil {
		return nil, err
	}
	return testOutPool(activities, exercises), nil
}

func (s Service) today() string {
	return s.now().Format("2006-01-02")
}

// testOutInfo says whether the lesson can be skipped and what happened today.
func (s Service) testOutInfo(userID uint, ctx lessonContext) (TestOutInfo, []models.Exercise, error) {
	info := TestOutInfo{ItemCount: TestOutItemCount, PassScore: TestOutPassScore}
	today, found, err := s.repository.FindTodayTestOut(userID, ctx.lesson.ID, s.today())
	if err != nil {
		return info, nil, err
	}
	if found {
		id := today.ID
		info.TestOutID = &id
		info.TodayStatus = today.Status
	}

	switch {
	case ctx.status == models.LessonStatusCompleted:
		info.Reason = TestOutReasonCompleted
		return info, nil, nil
	case hasCheckpoint(ctx.activities):
		info.Reason = TestOutReasonCheckpoint
		return info, nil, nil
	}
	pool, err := s.lessonPool(ctx.activities)
	if err != nil {
		return info, nil, err
	}
	if len(pool) < TestOutItemCount {
		info.Reason = TestOutReasonTooFew
		return info, nil, nil
	}
	info.Available = true
	return info, pool, nil
}

func hasCheckpoint(activities []models.LessonActivity) bool {
	for _, activity := range activities {
		if activity.Type == models.ActivityCheckpoint {
			return true
		}
	}
	return false
}

// GetTestOut returns whether the lesson can be skipped and today's test, if any.
func (s Service) GetTestOut(userID, lessonID uint) (TestOutResponse, error) {
	ctx, err := s.loadLessonContext(userID, lessonID)
	if err != nil {
		return TestOutResponse{}, err
	}
	info, _, err := s.testOutInfo(userID, ctx)
	if err != nil {
		return TestOutResponse{}, err
	}
	result := TestOutResponse{Lesson: lessonSummary(ctx), Info: info}
	if info.TestOutID != nil {
		testOut, found, err := s.repository.FindTestOut(userID, *info.TestOutID, false)
		if err != nil {
			return TestOutResponse{}, err
		}
		if found {
			detail, err := s.testOutDetail(testOut)
			if err != nil {
				return TestOutResponse{}, err
			}
			result.TestOut = &detail
		}
	}
	return result, nil
}

// StartTestOut draws today's test for a lesson, or returns the open one.
func (s Service) StartTestOut(userID, lessonID uint) (TestOutResponse, error) {
	ctx, err := s.loadLessonContext(userID, lessonID)
	if err != nil {
		return TestOutResponse{}, err
	}
	info, pool, err := s.testOutInfo(userID, ctx)
	if err != nil {
		return TestOutResponse{}, err
	}
	if info.TestOutID != nil {
		if info.TodayStatus != models.TestOutInProgress {
			return TestOutResponse{}, ErrTestOutUsedToday
		}
		return s.GetTestOut(userID, lessonID)
	}
	if !info.Available {
		return TestOutResponse{}, ErrTestOutUnavailable
	}

	day := s.today()
	picked := drawExercises(pool, TestOutItemCount, testOutSeed(userID, lessonID, day))
	ids := make([]uint, 0, len(picked))
	for _, exercise := range picked {
		ids = append(ids, exercise.ID)
	}
	idsJSON, _ := json.Marshal(ids)
	testOut := models.LessonTestOut{
		UserID:          userID,
		LessonID:        lessonID,
		Day:             day,
		Status:          models.TestOutInProgress,
		ExerciseIDsJSON: datatypes.JSON(idsJSON),
		ResultsJSON:     datatypes.JSON("{}"),
	}
	if err := s.repository.CreateTestOut(&testOut); err != nil {
		// A double click created it first: return that one.
		if _, found, findErr := s.repository.FindTodayTestOut(userID, lessonID, day); findErr == nil && found {
			return s.GetTestOut(userID, lessonID)
		}
		return TestOutResponse{}, fmt.Errorf("create test-out: %w", err)
	}
	return s.GetTestOut(userID, lessonID)
}

func testOutSeed(userID, lessonID uint, day string) int64 {
	h := fnv.New64a()
	_ = json.NewEncoder(h).Encode([]any{"test-out", userID, lessonID, day})
	return int64(h.Sum64() & (1<<62 - 1))
}

// AnswerTestOut grades one item of an open test-out. Wrong answers go to
// the mistake log like lesson answers.
func (s Service) AnswerTestOut(ctx context.Context, userID, testOutID uint, req SubmitAnswerRequest) (AnswerResult, error) {
	testOut, found, err := s.repository.FindTestOut(userID, testOutID, false)
	if err != nil {
		return AnswerResult{}, err
	}
	if !found {
		return AnswerResult{}, ErrTestOutNotFound
	}
	if testOut.Status != models.TestOutInProgress {
		return AnswerResult{}, ErrTestOutFinished
	}
	exercises, err := s.testOutExercises(testOut)
	if err != nil {
		return AnswerResult{}, err
	}
	var exercise models.Exercise
	for _, candidate := range exercises {
		if candidate.ID == req.ExerciseID {
			exercise = candidate
		}
	}
	if exercise.ID == 0 {
		return AnswerResult{}, ErrExerciseNotInActivity
	}
	if _, answered := testOutResults(testOut)[key(exercise.ID)]; answered {
		return AnswerResult{}, ErrAlreadyAnswered
	}
	activity, err := s.repository.FindActivity(exercise.ActivityID)
	if err != nil {
		return AnswerResult{}, err
	}

	matched, err := Grade(exercise.Type, exercise.PayloadJSON, exercise.AnswerJSON, req.Answer)
	if err != nil {
		return AnswerResult{}, err
	}
	// AI runs outside the transaction: it can take seconds.
	graded := s.aiGrader.Resolve(ctx, userID, exercise, req.Answer, matched)
	now := s.now()
	result := AnswerResult{
		ExerciseID:    exercise.ID,
		Attempt:       1,
		IsCorrect:     graded.IsCorrect,
		ScoreRatio:    graded.ScoreRatio,
		Answer:        req.Answer,
		CorrectAnswer: graded.CorrectAnswer,
		ExplanationVI: exercise.ExplanationVI,
		AnsweredAt:    now,
		GradedBy:      graded.GradedBy,
		AIFeedback:    graded.AIFeedback,
		AIStatus:      graded.AIStatus,
	}

	err = s.repository.Transaction(func(tx Repository) error {
		locked, _, err := tx.FindTestOut(userID, testOutID, true)
		if err != nil {
			return err
		}
		if locked.Status != models.TestOutInProgress {
			return ErrTestOutFinished
		}
		results := testOutResults(locked)
		if _, answered := results[key(exercise.ID)]; answered {
			return ErrAlreadyAnswered
		}
		results[key(exercise.ID)] = result
		resultsJSON, _ := json.Marshal(results)
		locked.ResultsJSON = datatypes.JSON(resultsJSON)
		if err := tx.SaveTestOut(&locked); err != nil {
			return err
		}
		if err := tx.RecordGrammarAnswer(userID, exercise.SkillTag, graded.ScoreRatio, graded.IsCorrect, now); err != nil {
			return err
		}
		if mistake, ok := ExerciseMistake(userID, exercise, string(activity.Type), req.Answer, graded, now); ok {
			return tx.UpsertMistake(mistake)
		}
		return nil
	})
	if err != nil {
		return AnswerResult{}, err
	}
	return result, nil
}

// FinishTestOut scores the test. A pass marks every required activity of
// the lesson passed, completes the lesson (without the lesson's own XP),
// unlocks the next lesson and gives TestOutXP.
func (s Service) FinishTestOut(userID, testOutID uint) (FinishTestOutResponse, error) {
	testOut, found, err := s.repository.FindTestOut(userID, testOutID, false)
	if err != nil {
		return FinishTestOutResponse{}, err
	}
	if !found {
		return FinishTestOutResponse{}, ErrTestOutNotFound
	}
	if testOut.Status != models.TestOutInProgress {
		return FinishTestOutResponse{}, ErrTestOutFinished
	}
	ctx, err := s.loadLessonContext(userID, testOut.LessonID)
	if err != nil {
		return FinishTestOutResponse{}, err
	}
	exercises, err := s.testOutExercises(testOut)
	if err != nil {
		return FinishTestOutResponse{}, err
	}

	now := s.now()
	var response FinishTestOutResponse
	err = s.repository.Transaction(func(tx Repository) error {
		locked, _, err := tx.FindTestOut(userID, testOutID, true)
		if err != nil {
			return err
		}
		if locked.Status != models.TestOutInProgress {
			return ErrTestOutFinished
		}
		results := testOutResults(locked)
		answers := make([]models.UserExerciseAnswer, 0, len(results))
		for _, result := range results {
			answers = append(answers, models.UserExerciseAnswer{ExerciseID: result.ExerciseID, IsCorrect: result.IsCorrect, ScoreRatio: result.ScoreRatio})
		}
		score := scoreAttempt(exercises, answers).Score
		passed := score >= TestOutPassScore && ctx.status != models.LessonStatusCompleted

		locked.Score = &score
		locked.FinishedAt = &now
		locked.Status = models.TestOutFailed
		response.Passed = passed
		if !passed {
			return tx.SaveTestOut(&locked)
		}

		locked.Status = models.TestOutPassed
		for _, activity := range ctx.activities {
			if !activity.IsRequired {
				continue
			}
			row, found, err := tx.FindActivityProgressForUpdate(userID, activity.ID)
			if err != nil {
				return err
			}
			if found && hasPassed(row) {
				ctx.progress[activity.ID] = row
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
			ctx.progress[activity.ID] = row
		}

		lessonResult, _, err := s.updateLessonProgress(tx, userID, ctx, now, false)
		if err != nil {
			return err
		}
		sourceID := locked.ID
		created, err := tx.AwardXP(xpmodule.AwardInput{
			UserID:           userID,
			SourceType:       xpmodule.EventLessonTestOut,
			SourceID:         &sourceID,
			XP:               TestOutXP,
			Description:      fmt.Sprintf("Skipped lesson %s", ctx.lesson.Title),
			AwardedAt:        now,
			PreventDuplicate: true,
		})
		if err != nil {
			return fmt.Errorf("award test-out xp: %w", err)
		}
		if created {
			locked.XPAwarded = TestOutXP
			lessonResult.XPAwarded = TestOutXP
		}
		response.Lesson = &lessonResult
		if err := tx.SaveTestOut(&locked); err != nil {
			return err
		}
		if err := tx.RecordDailyActivity(userID, activitymodule.Event{
			LessonsDoneDelta: boolToInt(lessonResult.JustCompleted),
			XPEarnedDelta:    locked.XPAwarded,
			OccurredAt:       now,
		}); err != nil {
			return fmt.Errorf("record daily activity: %w", err)
		}
		if lessonResult.JustCompleted {
			if err := tx.CheckAchievements(userID); err != nil {
				return fmt.Errorf("check achievements: %w", err)
			}
		}
		next, found, err := tx.NextLesson(ctx.lesson)
		if err != nil {
			return err
		}
		if found {
			id := next.ID
			response.NextLessonID = &id
		}
		return nil
	})
	if err != nil {
		return FinishTestOutResponse{}, err
	}

	finished, _, err := s.repository.FindTestOut(userID, testOutID, false)
	if err != nil {
		return FinishTestOutResponse{}, err
	}
	response.TestOut, err = s.testOutDetail(finished)
	return response, err
}

func (s Service) testOutExercises(testOut models.LessonTestOut) ([]models.Exercise, error) {
	var ids []uint
	_ = json.Unmarshal(testOut.ExerciseIDsJSON, &ids)
	exercises, err := s.repository.FindExercisesByIDs(ids)
	if err != nil {
		return nil, err
	}
	byID := make(map[uint]models.Exercise, len(exercises))
	for _, exercise := range exercises {
		byID[exercise.ID] = exercise
	}
	ordered := make([]models.Exercise, 0, len(ids))
	for i, id := range ids {
		if exercise, ok := byID[id]; ok {
			exercise.OrderIndex = i + 1
			ordered = append(ordered, exercise)
		}
	}
	return ordered, nil
}

func (s Service) testOutDetail(testOut models.LessonTestOut) (TestOutDetail, error) {
	exercises, err := s.testOutExercises(testOut)
	if err != nil {
		return TestOutDetail{}, err
	}
	results := testOutResults(testOut)
	detail := TestOutDetail{
		ID:         testOut.ID,
		LessonID:   testOut.LessonID,
		Status:     testOut.Status,
		Score:      testOut.Score,
		PassScore:  TestOutPassScore,
		XPAwarded:  testOut.XPAwarded,
		FinishedAt: testOut.FinishedAt,
		Exercises:  make([]ExerciseResponse, 0, len(exercises)),
		Answers:    []AnswerResult{},
	}
	for _, exercise := range exercises {
		detail.Exercises = append(detail.Exercises, ExerciseResponse{
			ID:         exercise.ID,
			Type:       exercise.Type,
			Prompt:     exercise.Prompt,
			Payload:    rawJSON(exercise.PayloadJSON),
			Points:     exercise.Points,
			OrderIndex: exercise.OrderIndex,
		})
		if result, ok := results[key(exercise.ID)]; ok {
			detail.Answers = append(detail.Answers, result)
		}
	}
	return detail, nil
}

func testOutResults(testOut models.LessonTestOut) map[string]AnswerResult {
	results := map[string]AnswerResult{}
	_ = json.Unmarshal(testOut.ResultsJSON, &results)
	return results
}

func key(id uint) string {
	return strconv.FormatUint(uint64(id), 10)
}

func lessonSummary(ctx lessonContext) LessonSummary {
	return LessonSummary{ID: ctx.lesson.ID, Title: ctx.lesson.Title, Slug: ctx.lesson.Slug, Status: ctx.status}
}
