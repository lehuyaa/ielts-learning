package lessonactivity

import (
	"encoding/binary"
	"testing"

	"ielts-learning/backend/internal/models"
	"ielts-learning/backend/internal/shared/ai"
)

func TestLongTurnCardDefaults(t *testing.T) {
	card := longTurnCard([]byte(`{"title":"A trip","prompts":["where","when"],"maxSeconds":600}`))
	if card.PrepSeconds != 60 || card.MinSeconds != 60 || card.MaxSeconds != MaxLongTurnSeconds {
		t.Fatalf("defaults: %+v", card)
	}
	if longTurnMinScore([]byte(`{}`)) != 60 || longTurnMinScore([]byte(`{"minScore":50}`)) != 50 {
		t.Fatal("min score")
	}
}

func TestFinishLongTurnReport(t *testing.T) {
	card := LongTurnCard{MinSeconds: 60}
	pronunciation := 12
	report := finishLongTurnReport(LongTurnReport{
		Scores:   LongTurnScores{FluencyCoherence: 8, Vocabulary: 6, Grammar: 0, Pronunciation: &pronunciation},
		Mistakes: []LongTurnMistake{{Wrong: " goed ", Correct: "went"}, {Wrong: "same", Correct: "Same"}, {Wrong: ""}},
	}, card, 90, 180, 120)
	if report.Scores.Grammar != 1 || *report.Scores.Pronunciation != 10 || report.Overall != 63 {
		t.Fatalf("scores: %+v overall %d", report.Scores, report.Overall)
	}
	if len(report.Mistakes) != 1 || report.Mistakes[0].Wrong != "goed" || report.WordsPerMinute != 120 {
		t.Fatalf("mistakes / pace: %+v", report)
	}
	if report.MissedPrompts == nil || report.ImprovedSentences == nil {
		t.Fatal("lists must not be nil")
	}
	short := finishLongTurnReport(LongTurnReport{Scores: LongTurnScores{FluencyCoherence: 9, Vocabulary: 7, Grammar: 7}}, card, 40, 80, 120)
	if short.Scores.FluencyCoherence != 5 || short.Overall != 63 {
		t.Fatalf("under the minimum time fluency is capped at 5: %+v", short)
	}
	tooShort := finishLongTurnReport(LongTurnReport{Scores: LongTurnScores{FluencyCoherence: 9, Vocabulary: 7, Grammar: 7}}, card, 20, 40, 120)
	if tooShort.Scores.FluencyCoherence != 3 {
		t.Fatalf("under half the minimum time fluency is capped at 3: %+v", tooShort.Scores)
	}
}

func TestClarityScore(t *testing.T) {
	if clarityScore(nil) != nil || clarityScore([]ai.TranscriptionSegment{{Start: 0, End: 3}}) != nil {
		t.Fatal("no confidence, no score")
	}
	clear := clarityScore([]ai.TranscriptionSegment{{Start: 0, End: 5, AvgLogprob: -0.05}})
	unclear := clarityScore([]ai.TranscriptionSegment{{Start: 0, End: 5, AvgLogprob: -1.2}})
	if clear == nil || unclear == nil || *clear < 9 || *unclear > 2 {
		t.Fatalf("clear %v unclear %v", *clear, *unclear)
	}
}

func TestWavSeconds(t *testing.T) {
	wav := make([]byte, 44+16000*2*3)
	binary.LittleEndian.PutUint16(wav[22:], 1)
	binary.LittleEndian.PutUint32(wav[24:], 16000)
	if got := wavSeconds(wav); got != 3 {
		t.Fatalf("got %v", got)
	}
}

func TestGradeLongTurnAnswer(t *testing.T) {
	result, err := Grade(models.ExerciseLongTurn, []byte(`{}`), []byte(`{"minScore":60}`), []byte(`{"attemptId":7}`))
	if err != nil || result.LongTurnAttempt != 7 {
		t.Fatalf("attempt id: %+v %v", result, err)
	}
	if _, err := Grade(models.ExerciseLongTurn, []byte(`{}`), []byte(`{}`), []byte(`{"text":"hi"}`)); err == nil {
		t.Fatal("a long turn needs an attempt")
	}
	if pass, fail := gradeLongTurn(72, 60), gradeLongTurn(55, 60); !pass.IsCorrect || fail.IsCorrect || fail.ScoreRatio != 0.55 {
		t.Fatalf("pass %+v fail %+v", pass, fail)
	}
}

func TestCheckpointDrawKeepsLongTurns(t *testing.T) {
	var exercises []models.Exercise
	for i := 1; i <= 30; i++ {
		exercises = append(exercises, models.Exercise{ID: uint(i), Type: models.ExerciseMultipleChoice, SkillTag: "grammar"})
	}
	exercises = append(exercises, models.Exercise{ID: 99, Type: models.ExerciseLongTurn, SkillTag: "speaking"})
	for seed := int64(1); seed < 20; seed++ {
		drawn := checkpointDraw(exercises, 20, seed)
		if len(drawn) != 21 || drawn[20].ID != 99 || drawn[20].OrderIndex != 21 {
			t.Fatalf("seed %d: %d items, last %d", seed, len(drawn), drawn[len(drawn)-1].ID)
		}
		for _, exercise := range drawn[:20] {
			if exercise.Type == models.ExerciseLongTurn {
				t.Fatal("the long turn is not drawn twice")
			}
		}
	}
}
