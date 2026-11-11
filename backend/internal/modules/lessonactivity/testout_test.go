package lessonactivity

import (
	"testing"

	"gorm.io/datatypes"

	"ielts-learning/backend/internal/models"
)

func TestTestOutPool(t *testing.T) {
	activities := []models.LessonActivity{
		{ID: 1, Type: models.ActivityGrammar},
		{ID: 2, Type: models.ActivityListening},
		{ID: 3, Type: models.ActivitySpeaking},
		{ID: 4, Type: models.ActivityReading},
	}
	exercises := []models.Exercise{
		{ID: 10, ActivityID: 1, Type: models.ExerciseType("FILL_BLANK"), PayloadJSON: datatypes.JSON(`{"sentence":"I ___ a cat."}`)},
		{ID: 11, ActivityID: 2, Type: models.ExerciseType("DICTATION"), PayloadJSON: datatypes.JSON(`{"audioUrl":"/a.m4a"}`)},
		{ID: 12, ActivityID: 2, Type: models.ExerciseType("MULTIPLE_CHOICE"), PayloadJSON: datatypes.JSON(`{"options":[]}`)},
		{ID: 13, ActivityID: 3, Type: models.ExerciseSpeak, PayloadJSON: datatypes.JSON(`{"text":"Hi"}`)},
		{ID: 14, ActivityID: 4, Type: models.ExerciseType("TRUE_FALSE"), PayloadJSON: datatypes.JSON(`{"statement":"x"}`)},
	}
	pool := testOutPool(activities, exercises)
	if len(pool) != 2 || pool[0].ID != 10 || pool[1].ID != 11 {
		t.Fatalf("pool = %+v", pool)
	}
}

func TestTestOutSeedStable(t *testing.T) {
	if testOutSeed(1, 2, "2026-11-11") != testOutSeed(1, 2, "2026-11-11") {
		t.Fatal("same day must draw the same items")
	}
	if testOutSeed(1, 2, "2026-11-11") == testOutSeed(1, 2, "2026-11-12") {
		t.Fatal("another day draws again")
	}
}
