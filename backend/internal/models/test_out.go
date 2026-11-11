package models

import (
	"time"

	"gorm.io/datatypes"
)

// Lesson test-out states (Task 78).
const (
	TestOutInProgress = "IN_PROGRESS"
	TestOutPassed     = "PASSED"
	TestOutFailed     = "FAILED"
)

// LessonTestOut is a quick test that lets a learner skip a lesson they
// already know: a few items drawn from the lesson's exercises. One per
// lesson per day; passing marks the lesson done.
type LessonTestOut struct {
	ID              uint           `gorm:"primaryKey" json:"id"`
	UserID          uint           `gorm:"uniqueIndex:idx_test_out_day;not null" json:"userId"`
	LessonID        uint           `gorm:"uniqueIndex:idx_test_out_day;index;not null" json:"lessonId"`
	Day             string         `gorm:"size:10;uniqueIndex:idx_test_out_day;not null" json:"day"`
	Status          string         `gorm:"type:varchar(20);default:'IN_PROGRESS';not null" json:"status"`
	ExerciseIDsJSON datatypes.JSON `gorm:"type:json;not null" json:"exerciseIds"`
	ResultsJSON     datatypes.JSON `gorm:"type:json" json:"results"`
	Score           *int           `json:"score"`
	XPAwarded       int            `gorm:"default:0;not null" json:"xpAwarded"`
	FinishedAt      *time.Time     `json:"finishedAt"`
	CreatedAt       time.Time      `json:"createdAt"`
	UpdatedAt       time.Time      `json:"updatedAt"`
}
