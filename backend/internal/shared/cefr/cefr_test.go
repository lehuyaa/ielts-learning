package cefr

import (
	"strings"
	"testing"
)

func TestRules(t *testing.T) {
	if MaxSentenceWords("") != 12 || MaxSentenceWords("a2") != 15 || MaxSentenceWords("B1") != 20 {
		t.Fatal("max words")
	}
	if !strings.Contains(WritingRubric("A2"), "tense consistency") || !strings.HasPrefix(WritingRubric(" a1 "), "A1:") {
		t.Fatal("rubric")
	}
}
