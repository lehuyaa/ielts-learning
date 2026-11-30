package lessonactivity

import (
	"errors"
	"strings"
	"testing"

	"ielts-learning/backend/internal/models"
)

func TestCountSentences(t *testing.T) {
	cases := map[string]int{
		"My name is Huy. I am a developer.":  2,
		"Hi! How are you? I'm fine...":       3,
		"I live in Hanoi":                    1,
		"  ":                                 0,
		"I like 3.5 hours of sleep. Really.": 2, // "3.5" is not a sentence end
	}
	for text, want := range cases {
		if got := countSentences(text); got != want {
			t.Errorf("countSentences(%q) = %d, want %d", text, got, want)
		}
	}
}

func TestFinishReportLocatesMistakes(t *testing.T) {
	text := "My name is Huy. I works in Hà Nội. He work too."
	report := finishReport(WritingReport{
		Scores: WritingScores{TaskAchievement: 8, Grammar: 6, Vocabulary: 7, Coherence: 12},
		Mistakes: []WritingMistake{
			{Wrong: "I works", Correct: "I work", SkillTag: "grammar:g3-present-simple"},
			{Wrong: "He work", Correct: "He works", SkillTag: "grammar:g3-present-simple"},
			{Wrong: "not in text", Correct: "x"},
			{Wrong: "same", Correct: "same"},
		},
	}, text)

	if report.Scores.Coherence != 10 || report.Overall != 78 {
		t.Fatalf("scores %+v overall %d", report.Scores, report.Overall)
	}
	if len(report.Mistakes) != 3 || !report.RewriteRequired {
		t.Fatalf("mistakes %+v", report.Mistakes)
	}
	// UTF-16 offsets: "Hà Nội" has multi-byte letters before "He work".
	runes := []rune(text)
	first, second := report.Mistakes[0], report.Mistakes[1]
	if string(runes[first.Start:first.End]) != "I works" || string(runes[second.Start:second.End]) != "He work" {
		t.Fatalf("offsets %d-%d, %d-%d", first.Start, first.End, second.Start, second.End)
	}
	if report.Mistakes[2].Start != -1 {
		t.Fatalf("missing quote should have -1, got %d", report.Mistakes[2].Start)
	}
}

func TestParagraphsAndWords(t *testing.T) {
	text := "  First paragraph here.\n\nSecond one, with   don't and well-known.\nThird.\n"
	spans := paragraphSpans(text)
	if len(spans) != 3 || text[spans[0][0]:spans[0][1]] != "First paragraph here." || text[spans[2][0]:spans[2][1]] != "Third." {
		t.Fatalf("spans %v", spans)
	}
	if paragraphOf(spans, strings.Index(text, "don't")) != 2 || paragraphOf(spans, 0) != 0 {
		t.Fatal("paragraph of an offset")
	}
	if got := countWords(text); got != 10 {
		t.Fatalf("words %d", got)
	}
	if numbered := numberedParagraphs(text); !strings.HasPrefix(numbered, "[1] First") || !strings.Contains(numbered, "\n\n[3] Third.") {
		t.Fatalf("numbered %q", numbered)
	}
}

func TestWordCountLength(t *testing.T) {
	content := writingContent(models.LessonActivity{ContentJSON: []byte(`{"minWords":150,"maxWords":180}`)})
	if content.MinSentences != 0 || content.MaxWords != 180 {
		t.Fatalf("content %+v", content)
	}
	if err := checkLength(strings.Repeat("word ", 100), content); !errors.Is(err, ErrWritingTooShort) {
		t.Fatalf("100 words: %v", err)
	}
	if err := checkLength(strings.Repeat("word ", 110), content); err != nil {
		t.Fatalf("110 words is graded: %v", err)
	}
	if err := checkLength(strings.Repeat("word ", 280), content); !errors.Is(err, ErrWritingTooLong) {
		t.Fatalf("280 words: %v", err)
	}
	plan := WritingContent{MinWords: 150, MaxWords: 180, ParagraphPlan: []ParagraphStep{{Title: "Introduction"}, {Title: "Body"}}}
	if rule := lengthRule(plan, "One two.\nThree."); !strings.Contains(rule, "150-180 words") || !strings.Contains(rule, "1. Introduction; 2. Body") || !strings.Contains(rule, "3 words in 2 paragraph") {
		t.Fatalf("rule %q", rule)
	}
}

func TestFinishReportParagraphs(t *testing.T) {
	text := "I like it.\nShe go to work every day."
	report := finishReport(WritingReport{
		Mistakes:       []WritingMistake{{Wrong: "go", Correct: "goes"}},
		ParagraphNotes: []ParagraphNote{{Paragraph: 2, CommentVI: "Ổn."}, {Paragraph: 5, CommentVI: "x"}, {Paragraph: 1, CommentVI: " "}},
	}, text)
	if report.Mistakes[0].Paragraph != 2 || len(report.ParagraphNotes) != 1 || report.ParagraphCount != 2 || report.WordCount != 9 {
		t.Fatalf("report %+v", report)
	}
}
