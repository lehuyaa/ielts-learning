package lessonactivity

import (
	"strings"
	"testing"
)

func TestWritingRulesFollowLevel(t *testing.T) {
	var grader *AIGrader
	a1 := grader.writingRules("A1")
	a2 := grader.writingRules("A2")
	if !strings.Contains(a1, "g9-future") || strings.Contains(a1, "%s") {
		t.Fatalf("A1 rules: %s", a1)
	}
	if !strings.Contains(a2, "tense consistency") || strings.Contains(a1, "tense consistency") {
		t.Fatal("A2 rules must carry the A2 rubric only")
	}
}
