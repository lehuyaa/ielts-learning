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
