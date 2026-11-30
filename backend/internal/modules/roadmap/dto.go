package roadmap

import (
	"time"

	"ielts-learning/backend/internal/models"
)

type Response struct {
	Course     CourseResponse      `json:"course"`
	Summary    SummaryResponse     `json:"summary"`
	BandLevels []BandLevelResponse `json:"bandLevels"`
}

type CourseResponse struct {
	ID           uint              `json:"id"`
	Title        string            `json:"title"`
	Slug         string            `json:"slug"`
	Kind         models.CourseKind `json:"kind"`
	BandMin      float64           `json:"bandMin"`
	BandMax      float64           `json:"bandMax"`
	TotalWords   int               `json:"totalWords"`
	TotalLessons int               `json:"totalLessons"`
	TotalTopics  int               `json:"totalTopics"`
}

type SummaryResponse struct {
	TopicsCompleted int      `json:"topicsCompleted"`
	TotalTopics     int      `json:"totalTopics"`
	CurrentBand     *float64 `json:"currentBand"`
	WordsMastered   int      `json:"wordsMastered"`
	CurrentStreak   int      `json:"currentStreak"`
}

type BandLevelResponse struct {
	ID                 uint                `json:"id"`
	BandScore          float64             `json:"bandScore"`
	CEFRLevel          *string             `json:"cefrLevel"`
	Title              string              `json:"title"`
	Description        string              `json:"description"`
	Status             models.LessonStatus `json:"status"`
	ProgressPercentage int                 `json:"progressPercentage"`
	TopicsCompleted    int                 `json:"topicsCompleted"`
	TotalTopics        int                 `json:"totalTopics"`
	Topics             []TopicResponse     `json:"topics"`
	// LockedReason says why a CEFR level's weekly lessons are closed (Task 81):
	// the previous level to finish, or that they are not published yet. The
	// level's vocabulary topics stay open (Task D11).
	LockedReason *string `json:"lockedReason"`
	// CompletedAt is when the learner passed the level's final checkpoint —
	// the last lesson of its last week (Task 86).
	CompletedAt *time.Time `json:"completedAt"`
}

type TopicResponse struct {
	ID                 uint                `json:"id"`
	Title              string              `json:"title"`
	Slug               string              `json:"slug"`
	Track              models.TopicTrack   `json:"track"`
	Emoji              string              `json:"emoji"`
	Color              string              `json:"color"`
	Status             models.LessonStatus `json:"status"`
	LessonsCompleted   int                 `json:"lessonsCompleted"`
	TotalLessons       int                 `json:"totalLessons"`
	ProgressPercentage int                 `json:"progressPercentage"`
	Lessons            []LessonResponse    `json:"lessons"`
	// WeekTestOutLessonID is the week's checkpoint when it can be taken
	// early to skip the week (Task 79).
	WeekTestOutLessonID *uint `json:"weekTestOutLessonId"`
}

type LessonResponse struct {
	ID               uint                `json:"id"`
	Title            string              `json:"title"`
	Slug             string              `json:"slug"`
	Status           models.LessonStatus `json:"status"`
	RequiredScore    int                 `json:"requiredScore"`
	EstimatedMinutes int                 `json:"estimatedMinutes"`
	XPReward         int                 `json:"xpReward"`
	Score            *int                `json:"score"`
	BestScore        *int                `json:"bestScore"`
}
