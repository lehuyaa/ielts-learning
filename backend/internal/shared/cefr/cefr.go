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
		return "B1: expect 2-4 paragraphs: an email, letter or story of about 120-150 words, or an opinion essay of about 150-180 words with an introduction, body paragraphs and a conclusion. Check a range of tenses (narrative tenses, present perfect continuous, passives, conditionals), linking words (however, although, in addition, as a result, on the other hand) and that every opinion has a reason or an example. Mention it when the text is much shorter or longer than asked or is not in paragraphs."
	default:
		return Normalize(level) + ": expect clear, well organised text with a range of structures."
	}
}

// StudyHours is the Cambridge guided-learning time for one level on top of
// the previous one (spec §2.5): A1 90-100 h from zero, A2 90-100 h more,
// B1 180-200 h more, B2 about 150-200 h more.
func StudyHours(level string) (int, int) {
	switch Normalize(level) {
	case "B1":
		return 180, 200
	case "B2":
		return 150, 200
	default:
		return 90, 100
	}
}

// MaxPassageWords is the longest listening or reading passage expected at a
// level (spec §2.4, §2.6); longer ones get an import warning (Task 91).
func MaxPassageWords(level string, listening bool) int {
	switch Normalize(level) {
	case "A1":
		return 150
	case "A2":
		if listening {
			return 300
		}
		return 280
	case "B1":
		if listening {
			return 450
		}
		return 400
	default:
		if listening {
			return 700
		}
		return 600
	}
}
