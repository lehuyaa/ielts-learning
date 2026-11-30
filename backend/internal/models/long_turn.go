package models

import (
	"time"

	"gorm.io/datatypes"
)

// LongTurnAttempt is one graded talk for a LONG_TURN exercise (Task 89):
// the transcript of the recording (or the text the learner typed when no
// microphone was available) and the AI feedback. The audio is not stored.
type LongTurnAttempt struct {
	ID              uint           `gorm:"primaryKey" json:"id"`
	UserID          uint           `gorm:"index:idx_long_turn_user_exercise;not null" json:"userId"`
	ExerciseID      uint           `gorm:"index:idx_long_turn_user_exercise;not null" json:"exerciseId"`
	Transcript      string         `gorm:"type:text;not null" json:"transcript"`
	Typed           bool           `gorm:"not null;default:false" json:"typed"`
	DurationSeconds float64        `gorm:"not null;default:0" json:"durationSeconds"`
	Score           int            `gorm:"not null" json:"score"`
	ReportJSON      datatypes.JSON `gorm:"type:json" json:"report"`
	CreatedAt       time.Time      `json:"createdAt"`
}
