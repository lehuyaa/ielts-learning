package cefr

import (
	"strings"
	"testing"
)

func TestRules(t *testing.T) {
	if MaxSentenceWords("") != 12 || MaxSentenceWords("a2") != 15 || MaxSentenceWords("B1") != 20 {
		t.Fatal("max words")
	}
	if low, high := StudyHours("B1"); low != 180 || high != 200 {
		t.Fatal("B1 hours")
	}
	if !strings.Contains(WritingRubric("b1"), "paragraphs") {
		t.Fatal("B1 rubric")
	}
	if !strings.Contains(WritingRubric("A2"), "tense consistency") || !strings.HasPrefix(WritingRubric(" a1 "), "A1:") {
		t.Fatal("rubric")
	}
}
