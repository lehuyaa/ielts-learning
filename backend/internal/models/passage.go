package models

import (
	"time"

	"gorm.io/datatypes"
	"gorm.io/gorm"
)

// PassageGenre is the kind of text or recording (docs/foundation-spec.md §3.3).
type PassageGenre string

const (
	GenreDialogue  PassageGenre = "DIALOGUE"
	GenreMessage   PassageGenre = "MESSAGE"
	GenreEmail     PassageGenre = "EMAIL"
	GenreNotice    PassageGenre = "NOTICE"
	GenreMenu      PassageGenre = "MENU"
	GenreSchedule  PassageGenre = "SCHEDULE"
	GenreArticle   PassageGenre = "ARTICLE"
	GenreProfile   PassageGenre = "PROFILE"
	GenreMonologue PassageGenre = "MONOLOGUE"
	// A2 reading texts (spec §2.4, Task D14): reviews, adverts and rules.
	GenreReview PassageGenre = "REVIEW"
	GenreAd     PassageGenre = "AD"
	GenreRules  PassageGenre = "RULES"
	// B1 (Task 91): listening monologues and longer texts.
	GenreAnnouncement PassageGenre = "ANNOUNCEMENT"
	GenreTalk         PassageGenre = "TALK"
	GenrePodcast      PassageGenre = "PODCAST"
	GenreVoicemail    PassageGenre = "VOICEMAIL"
	GenreReport       PassageGenre = "REPORT"
	GenreBlog         PassageGenre = "BLOG"
	GenreGuide        PassageGenre = "GUIDE"
)

// Passage is a text and/or recording used by LISTENING and READING
// activities. SegmentsJSON holds the sentences, each with either its own
// audio file or start/end times inside AudioURL, which makes sentence replay,
// dictation and shadowing possible.
type Passage struct {
	ID           uint           `gorm:"primaryKey" json:"id"`
	Slug         string         `gorm:"size:150;uniqueIndex;not null" json:"slug"`
	CEFRLevel    string         `gorm:"column:cefr_level;size:5;index" json:"cefrLevel"`
	Genre        PassageGenre   `gorm:"type:varchar(30);not null" json:"genre"`
	Title        string         `gorm:"size:255;not null" json:"title"`
	BodyText     string         `gorm:"type:text;not null" json:"bodyText"`
	AudioURL     *string        `gorm:"size:500" json:"audioUrl"`
	SegmentsJSON datatypes.JSON `gorm:"type:json" json:"segments"`
	GlossaryJSON datatypes.JSON `gorm:"type:json" json:"glossary"`
	Source       string         `gorm:"size:255" json:"source"`
	WordCount    int            `gorm:"default:0;not null" json:"wordCount"`
	CreatedAt    time.Time      `json:"createdAt"`
	UpdatedAt    time.Time      `json:"updatedAt"`
	DeletedAt    gorm.DeletedAt `gorm:"index" json:"-"`
}

// IsListening reports whether a genre is a recording to listen to (a
// dialogue or a monologue) rather than a text to read (Task 91).
func (genre PassageGenre) IsListening() bool {
	switch genre {
	case GenreDialogue, GenreMonologue, GenreAnnouncement, GenreTalk, GenrePodcast, GenreVoicemail:
		return true
	}
	return false
}
