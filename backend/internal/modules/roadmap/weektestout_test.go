package roadmap

import (
	"testing"
	"time"

	"ielts-learning/backend/internal/models"
)

func TestWeekTestOutLesson(t *testing.T) {
	core := models.Topic{Track: models.TopicTrack("CORE")}
	lessons := []LessonResponse{{ID: 1, Status: models.LessonStatusUnlocked}, {ID: 2, Status: models.LessonStatusLocked}, {ID: 3, Status: models.LessonStatusLocked}}
	if got := weekTestOutLesson(core, lessons, map[uint]bool{3: true}); got == nil || *got != 3 {
		t.Fatalf("open week: got %v", got)
	}
	if got := weekTestOutLesson(core, lessons, map[uint]bool{}); got != nil {
		t.Fatal("no checkpoint, no test-out")
	}
	lessons[0].Status = models.LessonStatusLocked
	if got := weekTestOutLesson(core, lessons, map[uint]bool{3: true}); got != nil {
		t.Fatal("a week that has not started cannot be skipped")
	}
}

func TestLevelLockedReason(t *testing.T) {
	a1, a2 := "A1", "A2"
	previous := BandLevelResponse{CEFRLevel: &a1, Status: models.LessonStatusInProgress}
	vocab := TopicResponse{Track: models.TopicTrackVocabulary, Lessons: []LessonResponse{{Status: models.LessonStatusUnlocked}}}
	week := TopicResponse{Track: models.TopicTrackCore, Lessons: []LessonResponse{{Status: models.LessonStatusLocked}}}

	band := BandLevelResponse{CEFRLevel: &a2, Status: models.LessonStatusLocked}
	if got := levelLockedReason(previous, band); got == nil || *got != "Nội dung cấp này đang được soạn." {
		t.Fatalf("empty level: got %v", got)
	}
	band = BandLevelResponse{CEFRLevel: &a2, Status: models.LessonStatusUnlocked, Topics: []TopicResponse{vocab}}
	if got := levelLockedReason(previous, band); got == nil || *got != "Bài học theo tuần của cấp này đang được soạn." {
		t.Fatalf("vocabulary only: got %v", got)
	}
	band.Topics = []TopicResponse{vocab, week}
	if got := levelLockedReason(previous, band); got == nil || *got != "Hoàn thành A1 để mở A2." {
		t.Fatalf("first week locked: got %v", got)
	}
	band.Topics[1].Lessons[0].Status = models.LessonStatusUnlocked
	if levelLockedReason(previous, band) != nil {
		t.Fatal("an open first week has no reason")
	}
}

func TestLevelCompletedAt(t *testing.T) {
	a1 := "A1"
	done := time.Date(2026, 11, 12, 8, 0, 0, 0, time.UTC)
	week1 := TopicResponse{Track: models.TopicTrackCore, Lessons: []LessonResponse{{ID: 1, Status: models.LessonStatusCompleted}, {ID: 2, Status: models.LessonStatusCompleted}}}
	week2 := TopicResponse{Track: models.TopicTrackCore, Lessons: []LessonResponse{{ID: 3, Status: models.LessonStatusUnlocked}, {ID: 4, Status: models.LessonStatusLocked}}}
	vocab := TopicResponse{Track: models.TopicTrackVocabulary, Lessons: []LessonResponse{{ID: 5, Status: models.LessonStatusUnlocked}}}
	progress := map[uint]models.UserLessonProgress{4: {CompletedAt: &done}}

	band := BandLevelResponse{CEFRLevel: &a1, Topics: []TopicResponse{week1, week2, vocab}}
	if levelCompletedAt(band, progress) != nil {
		t.Fatal("the last week's checkpoint is not passed yet")
	}
	band.Topics[1].Lessons[1].Status = models.LessonStatusCompleted
	if got := levelCompletedAt(band, progress); got == nil || !got.Equal(done) {
		t.Fatalf("passed final checkpoint: got %v", got)
	}
	if levelCompletedAt(BandLevelResponse{Topics: band.Topics}, progress) != nil {
		t.Fatal("a band without a CEFR level is never completed")
	}
}
