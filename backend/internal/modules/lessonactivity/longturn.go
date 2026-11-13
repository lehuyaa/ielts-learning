package lessonactivity

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"math"
	"strings"
	"time"

	"gorm.io/datatypes"

	"ielts-learning/backend/internal/models"
	"ielts-learning/backend/internal/shared/ai"
)

// Long turn (Task 89): a topic card, one minute to prepare and one or two
// minutes of talk, like IELTS Speaking Part 2. The recording is transcribed,
// the AI comments on it and the attempt is submitted as the answer
// {"attemptId"}.

var (
	ErrNotLongTurn      = errors.New("not a long-turn exercise")
	ErrLongTurnNoInput  = errors.New("a recording or a typed talk is required")
	ErrLongTurnNoSpeech = errors.New("no speech found in the recording")
	ErrLongTurnTooShort = errors.New("the talk is too short to grade")
)

const (
	defaultLongTurnPrep     = 60
	defaultLongTurnMin      = 60
	defaultLongTurnMax      = 120
	defaultLongTurnMinScore = 60
	// MaxLongTurnSeconds is the longest recording accepted.
	MaxLongTurnSeconds = 180
	// minLongTurnWords is the shortest talk worth grading.
	minLongTurnWords = 15
	// typedWordsPerSecond turns a typed talk into speaking time (120 wpm).
	typedWordsPerSecond = 2.0
)

// LongTurnCard is a LONG_TURN exercise's payload.
type LongTurnCard struct {
	Title       string   `json:"title"`
	Prompts     []string `json:"prompts"`
	Phrases     []string `json:"phrases"`
	PrepSeconds int      `json:"prepSeconds"`
	MinSeconds  int      `json:"minSeconds"`
	MaxSeconds  int      `json:"maxSeconds"`
}

func longTurnCard(payload []byte) LongTurnCard {
	var card LongTurnCard
	_ = json.Unmarshal(payload, &card)
	if card.PrepSeconds <= 0 {
		card.PrepSeconds = defaultLongTurnPrep
	}
	if card.MinSeconds <= 0 {
		card.MinSeconds = defaultLongTurnMin
	}
	if card.MaxSeconds < card.MinSeconds {
		card.MaxSeconds = max(defaultLongTurnMax, card.MinSeconds)
	}
	card.MaxSeconds = min(card.MaxSeconds, MaxLongTurnSeconds)
	return card
}

// longTurnMinScore is answer.minScore (default 60).
func longTurnMinScore(answer []byte) int {
	var key struct {
		MinScore int `json:"minScore"`
	}
	_ = json.Unmarshal(answer, &key)
	if key.MinScore <= 0 || key.MinScore > 100 {
		return defaultLongTurnMinScore
	}
	return key.MinScore
}

// LongTurnScores are 1-10 per criterion; Pronunciation is nil for a typed
// talk (and when the transcription gives no confidence).
type LongTurnScores struct {
	FluencyCoherence int  `json:"fluencyCoherence"`
	Vocabulary       int  `json:"vocabulary"`
	Grammar          int  `json:"grammar"`
	Pronunciation    *int `json:"pronunciation"`
}

type LongTurnMistake struct {
	Wrong         string `json:"wrong"`
	Correct       string `json:"correct"`
	SkillTag      string `json:"skillTag"`
	ExplanationVI string `json:"explanationVi"`
}

type ImprovedSentence struct {
	Original string `json:"original"`
	Improved string `json:"improved"`
}

// LongTurnReport is the feedback on one talk.
type LongTurnReport struct {
	Scores            LongTurnScores     `json:"scores"`
	Overall           int                `json:"overall"`
	MissedPrompts     []string           `json:"missedPrompts"`
	Mistakes          []LongTurnMistake  `json:"mistakes"`
	ImprovedSentences []ImprovedSentence `json:"improvedSentences"`
	FeedbackVI        string             `json:"feedbackVi"`
	WordCount         int                `json:"wordCount"`
	WordsPerMinute    int                `json:"wordsPerMinute"`
}

// LongTurnInput is a recording (16 kHz mono WAV) or, without a microphone, the
// talk typed by the learner.
type LongTurnInput struct {
	Audio      []byte
	Transcript string
}

// LongTurnAttemptResponse is a graded talk; submit {"attemptId": id} as the
// exercise answer.
type LongTurnAttemptResponse struct {
	ID              uint           `json:"id"`
	ExerciseID      uint           `json:"exerciseId"`
	Transcript      string         `json:"transcript"`
	Typed           bool           `json:"typed"`
	DurationSeconds float64        `json:"durationSeconds"`
	Score           int            `json:"score"`
	MinScore        int            `json:"minScore"`
	Passed          bool           `json:"passed"`
	Report          LongTurnReport `json:"report"`
	CreatedAt       time.Time      `json:"createdAt"`
}

var longTurnSchema = ai.Schema{
	Name: "long_turn_feedback",
	Schema: map[string]any{
		"type": "object",
		"properties": map[string]any{
			"scores": map[string]any{
				"type": "object",
				"properties": map[string]any{
					"fluencyCoherence": intField(), "vocabulary": intField(), "grammar": intField(),
				},
				"required":             []string{"fluencyCoherence", "vocabulary", "grammar"},
				"additionalProperties": false,
			},
			"missedPrompts": map[string]any{"type": "array", "items": map[string]any{"type": "string"},
				"description": "card prompts the learner did not talk about, copied from the card"},
			"mistakes": map[string]any{
				"type": "array",
				"items": map[string]any{
					"type": "object",
					"properties": map[string]any{
						"wrong":         map[string]any{"type": "string", "description": "exact words copied from the transcript"},
						"correct":       map[string]any{"type": "string"},
						"skillTag":      map[string]any{"type": "string"},
						"explanationVi": map[string]any{"type": "string"},
					},
					"required":             []string{"wrong", "correct", "skillTag", "explanationVi"},
					"additionalProperties": false,
				},
			},
			"improvedSentences": map[string]any{
				"type": "array",
				"items": map[string]any{
					"type": "object",
					"properties": map[string]any{
						"original": map[string]any{"type": "string"},
						"improved": map[string]any{"type": "string"},
					},
					"required":             []string{"original", "improved"},
					"additionalProperties": false,
				},
			},
			"feedbackVi": map[string]any{"type": "string"},
		},
		"required":             []string{"scores", "missedPrompts", "mistakes", "improvedSentences", "feedbackVi"},
		"additionalProperties": false,
	},
}

const longTurnRulesTemplate = `Rules:
- The transcript comes from speech recognition: ignore punctuation, capital letters and spelling; fillers (um, uh) and self-corrections are normal speech. %s
- scores 1-10 for CEFR %s (about IELTS 4-5 at B1): fluencyCoherence (talks at length with few long pauses, about 100-140 words per minute is natural, organises ideas and links them with first, then, because, so, however; covers the card), vocabulary (range of topic words, collocations, paraphrase when a word is missing), grammar (range of tenses and structures, and accuracy).
- Speaking time below the minimum of the card caps fluencyCoherence at 5.
- missedPrompts: the card prompts not talked about, copied exactly from the card.
- mistakes: at most 8 real errors that matter (grammar, wrong word), "wrong" copied exactly from the transcript (1-5 words), "correct" replaces exactly that span. skillTag: "grammar:<slug>" with one of these slugs when it fits: %s; otherwise "vocab:word-choice" or "speaking".
- improvedSentences: 2-3 sentences of the learner said in a more natural way at this level (keep their idea).
- explanationVi and feedbackVi in Vietnamese; feedbackVi: 2 short encouraging sentences, one strength and the most useful thing to work on.`

// WithLongTurnLimit sets the daily limit of long-turn gradings (spec §6.7).
func (g *AIGrader) WithLongTurnLimit(limit int) *AIGrader {
	g.longTurnLimit = limit
	return g
}

// GradeLongTurn transcribes the recording (unless typed), asks the AI for
// feedback and returns the transcript, speaking time and report.
func (g *AIGrader) GradeLongTurn(ctx context.Context, userID uint, card LongTurnCard, level string, input LongTurnInput) (string, float64, LongTurnReport, error) {
	if g == nil || g.client == nil || !g.client.Configured() || (len(input.Audio) > 0 && g.transcriber == nil) {
		return "", 0, LongTurnReport{}, ErrAIUnavailable
	}
	typed := len(input.Audio) == 0
	transcript := strings.TrimSpace(input.Transcript)
	if typed && len(strings.Fields(transcript)) < minLongTurnWords {
		return "", 0, LongTurnReport{}, ErrLongTurnTooShort
	}
	allowed, err := g.takeQuota(userID, models.AIUsageLongTurn, g.longTurnLimit)
	if err != nil {
		return "", 0, LongTurnReport{}, err
	}
	if !allowed {
		return "", 0, LongTurnReport{}, ErrAILimitReached
	}

	var seconds float64
	var pronunciation *int
	if typed {
		seconds = float64(len(strings.Fields(transcript))) / typedWordsPerSecond
	} else {
		callCtx, cancel := context.WithTimeout(ctx, 3*g.timeout)
		transcription, err := g.transcriber.Transcribe(callCtx, "long-turn.wav", input.Audio)
		cancel()
		if err != nil {
			log.Printf("long turn transcription: %v", err)
			return "", 0, LongTurnReport{}, fmt.Errorf("%w: %v", ErrAIUnavailable, err)
		}
		transcript = strings.TrimSpace(transcription.Text)
		if transcript == "" {
			return "", 0, LongTurnReport{}, ErrLongTurnNoSpeech
		}
		seconds = transcription.Duration
		if seconds <= 0 {
			seconds = wavSeconds(input.Audio)
		}
		pronunciation = clarityScore(transcription.Segments)
	}
	words := len(strings.Fields(transcript))
	if words < minLongTurnWords {
		return "", 0, LongTurnReport{}, ErrLongTurnTooShort
	}
	wpm := 0
	if seconds > 0 {
		wpm = int(math.Round(float64(words) * 60 / seconds))
	}

	mode := "The learner spoke; speaking time and pace are measured."
	if typed {
		mode = "The learner had no microphone and typed the talk: judge it as a spoken answer, fluency only from length, organisation and linking."
	}
	system := "You give feedback on a 1-2 minute talk (like IELTS Speaking Part 2) by a Vietnamese adult learning English at CEFR " + level + ".\n" +
		fmt.Sprintf(longTurnRulesTemplate, mode, level, strings.Join(g.levelGrammarSlugs(level), ", "))
	length := fmt.Sprintf("Speaking time: %.0f s, %d words (%d words per minute)", seconds, words, wpm)
	if typed {
		length = fmt.Sprintf("Typed talk: %d words (about %.0f s of speech)", words, seconds)
	}
	user := fmt.Sprintf("Topic card: %s\nPrompts:\n- %s\nMinimum speaking time: %d s\n%s\n\nTranscript:\n%s",
		card.Title, strings.Join(card.Prompts, "\n- "), card.MinSeconds, length, transcript)

	callCtx, cancel := context.WithTimeout(ctx, 2*g.timeout)
	defer cancel()
	var report LongTurnReport
	if err := g.client.CompleteJSON(callCtx, []ai.Message{{Role: "system", Content: system}, {Role: "user", Content: user}}, longTurnSchema, &report); err != nil {
		log.Printf("long turn grading: %v", err)
		return "", 0, LongTurnReport{}, fmt.Errorf("%w: %v", ErrAIUnavailable, err)
	}
	report.Scores.Pronunciation = pronunciation
	return transcript, seconds, finishLongTurnReport(report, card, seconds, words, wpm), nil
}

// finishLongTurnReport clamps the scores, applies the length rule and
// computes overall = 10 × average of the scores given.
func finishLongTurnReport(report LongTurnReport, card LongTurnCard, seconds float64, words, wpm int) LongTurnReport {
	clamp := func(value int) int { return max(1, min(10, value)) }
	report.Scores.FluencyCoherence = clamp(report.Scores.FluencyCoherence)
	report.Scores.Vocabulary = clamp(report.Scores.Vocabulary)
	report.Scores.Grammar = clamp(report.Scores.Grammar)
	switch {
	case seconds < float64(card.MinSeconds)/2:
		report.Scores.FluencyCoherence = min(report.Scores.FluencyCoherence, 3)
	case seconds < float64(card.MinSeconds):
		report.Scores.FluencyCoherence = min(report.Scores.FluencyCoherence, 5)
	}
	sum, count := report.Scores.FluencyCoherence+report.Scores.Vocabulary+report.Scores.Grammar, 3
	if report.Scores.Pronunciation != nil {
		value := clamp(*report.Scores.Pronunciation)
		report.Scores.Pronunciation = &value
		sum, count = sum+value, 4
	}
	report.Overall = int(math.Round(float64(sum) * 10 / float64(count)))

	mistakes := make([]LongTurnMistake, 0, len(report.Mistakes))
	for _, mistake := range report.Mistakes {
		mistake.Wrong, mistake.Correct = strings.TrimSpace(mistake.Wrong), strings.TrimSpace(mistake.Correct)
		if mistake.Wrong == "" || strings.EqualFold(mistake.Wrong, mistake.Correct) {
			continue
		}
		mistakes = append(mistakes, mistake)
		if len(mistakes) == 8 {
			break
		}
	}
	report.Mistakes = mistakes
	if report.MissedPrompts == nil {
		report.MissedPrompts = []string{}
	}
	if report.ImprovedSentences == nil {
		report.ImprovedSentences = []ImprovedSentence{}
	}
	report.WordCount, report.WordsPerMinute = words, wpm
	return report
}

// clarityScore turns Whisper's confidence in the words (segment avg_logprob,
// weighted by duration) into a 1-10 pronunciation estimate: how easily the
// speech was understood. nil when the model returns no confidence.
func clarityScore(segments []ai.TranscriptionSegment) *int {
	var weighted, total float64
	for _, segment := range segments {
		length := math.Max(segment.End-segment.Start, 0.1)
		if segment.AvgLogprob == 0 && segment.NoSpeechProb == 0 {
			continue
		}
		weighted += math.Exp(segment.AvgLogprob) * length
		total += length
	}
	if total == 0 {
		return nil
	}
	confidence := weighted / total // ~0.4 hard to follow … ~0.95 very clear
	score := int(math.Round(1 + (confidence-0.4)/0.55*9))
	score = max(1, min(10, score))
	return &score
}

// wavSeconds is the length of a 16-bit PCM WAV (header of 44 bytes).
func wavSeconds(wav []byte) float64 {
	if len(wav) < 44 {
		return 0
	}
	rate := int(wav[24]) | int(wav[25])<<8 | int(wav[26])<<16 | int(wav[27])<<24
	channels := int(wav[22]) | int(wav[23])<<8
	if rate <= 0 || channels <= 0 {
		return 0
	}
	return float64(len(wav)-44) / float64(rate*channels*2)
}

// SubmitLongTurn grades a talk for a LONG_TURN exercise, stores the attempt,
// logs its mistakes and starts the activity attempt.
func (s Service) SubmitLongTurn(ctx context.Context, userID uint, exerciseID uint, input LongTurnInput) (LongTurnAttemptResponse, error) {
	exercises, err := s.repository.FindExercisesByIDs([]uint{exerciseID})
	if err != nil {
		return LongTurnAttemptResponse{}, err
	}
	if len(exercises) == 0 {
		return LongTurnAttemptResponse{}, ErrExerciseNotInActivity
	}
	exercise := exercises[0]
	if exercise.Type != models.ExerciseLongTurn {
		return LongTurnAttemptResponse{}, ErrNotLongTurn
	}
	activity, _, err := s.loadAccessibleActivity(userID, exercise.ActivityID)
	if err != nil {
		return LongTurnAttemptResponse{}, err
	}
	if len(input.Audio) == 0 && strings.TrimSpace(input.Transcript) == "" {
		return LongTurnAttemptResponse{}, ErrLongTurnNoInput
	}
	card := longTurnCard(exercise.PayloadJSON)
	transcript, seconds, report, err := s.aiGrader.GradeLongTurn(ctx, userID, card, s.repository.LevelOfActivity(activity.ID), input)
	if err != nil {
		return LongTurnAttemptResponse{}, err
	}

	now := s.now()
	reportJSON, _ := json.Marshal(report)
	attempt := models.LongTurnAttempt{
		UserID: userID, ExerciseID: exercise.ID, Transcript: transcript, Typed: len(input.Audio) == 0,
		DurationSeconds: math.Round(seconds*10) / 10, Score: report.Overall, ReportJSON: datatypes.JSON(reportJSON), CreatedAt: now,
	}
	err = s.repository.Transaction(func(tx Repository) error {
		if err := tx.SaveLongTurnAttempt(&attempt); err != nil {
			return err
		}
		if err := startAttempt(tx, userID, activity.ID, now); err != nil {
			return err
		}
		if err := recordLongTurnMistakes(tx, userID, report, now); err != nil {
			return err
		}
		return markLessonStarted(tx, userID, activity.LessonID, now)
	})
	if err != nil {
		return LongTurnAttemptResponse{}, err
	}
	return toLongTurnResponse(attempt, report, longTurnMinScore(exercise.AnswerJSON)), nil
}

func toLongTurnResponse(attempt models.LongTurnAttempt, report LongTurnReport, minScore int) LongTurnAttemptResponse {
	return LongTurnAttemptResponse{
		ID: attempt.ID, ExerciseID: attempt.ExerciseID, Transcript: attempt.Transcript, Typed: attempt.Typed,
		DurationSeconds: attempt.DurationSeconds, Score: attempt.Score, MinScore: minScore, Passed: attempt.Score >= minScore,
		Report: report, CreatedAt: attempt.CreatedAt,
	}
}

func recordLongTurnMistakes(tx Repository, userID uint, report LongTurnReport, now time.Time) error {
	wrongGrammar := map[string]bool{}
	for _, mistake := range report.Mistakes {
		tag := mistake.SkillTag
		if tag == "" {
			tag = "speaking"
		}
		if err := tx.UpsertMistake(models.LearnerMistake{
			UserID: userID, Source: models.MistakeFromSpeaking, SkillTag: truncate(tag, 80),
			WrongText: truncate(mistake.Wrong, 500), CorrectText: truncate(mistake.Correct, 500),
			ExplanationVI: mistake.ExplanationVI, Occurrences: 1, Status: models.MistakeOpen, LastSeenAt: now,
		}); err != nil {
			return err
		}
		if strings.HasPrefix(tag, "grammar:") && !wrongGrammar[tag] {
			wrongGrammar[tag] = true
			if err := tx.RecordGrammarAnswer(userID, tag, 0, false, now); err != nil {
				return err
			}
		}
	}
	return nil
}

// gradeLongTurn grades a submitted attempt: correct at minScore or more; the
// score ratio is the attempt's score.
func gradeLongTurn(score, minScore int) GradeResult {
	correct := map[string]int{"score": score, "minScore": minScore}
	return GradeResult{IsCorrect: score >= minScore, ScoreRatio: float64(score) / 100, CorrectAnswer: correct}
}
