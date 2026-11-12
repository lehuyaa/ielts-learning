// Package cefr holds the per-level rules used by AI prompts and checks
// (docs/foundation-spec.md §2.4, Task 82), so nothing is fixed to A1.
package cefr

import "strings"

// Default is the level used when a lesson has no CEFR level.
const Default = "A1"

// Normalize upper-cases a level and falls back to Default.
func Normalize(level string) string {
	level = strings.ToUpper(strings.TrimSpace(level))
	if level == "" {
		return Default
	}
	return level
}

// MaxSentenceWords is the longest sentence an exercise may use at a level.
func MaxSentenceWords(level string) int {
	switch Normalize(level) {
	case "A1":
		return 12
	case "A2":
		return 15
	case "B1":
		return 20
	default:
		return 25
	}
}

// WritingRubric is what the writing grader should expect at a level.
func WritingRubric(level string) string {
	switch Normalize(level) {
	case "A1":
		return "A1: short simple sentences are enough; reward correct basic word order, to be, present simple and simple linking with 'and' / 'but'."
	case "A2":
		return "A2: expect 8-12 sentences (about 80-120 words) with a clear beginning and end. Check tense consistency (past simple, present perfect, going to / will) and reward linking words such as because, so, but, then, after that."
	case "B1":
		return "B1: expect connected paragraphs, a range of tenses and linking words, and opinions with reasons."
	default:
		return Normalize(level) + ": expect clear, well organised text with a range of structures."
	}
}
