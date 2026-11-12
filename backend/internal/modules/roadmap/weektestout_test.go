package roadmap

import (
	"testing"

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
