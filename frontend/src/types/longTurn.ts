/** LONG_TURN topic card (Task 89): exercise.payload. */
export type LongTurnCard = {
  title: string
  prompts: string[]
  phrases?: string[]
  prepSeconds?: number
  minSeconds?: number
  maxSeconds?: number
}

export type LongTurnReport = {
  scores: {
    fluencyCoherence: number
    vocabulary: number
    grammar: number
    /** Estimated from how clearly the speech was recognised; null for a typed talk. */
    pronunciation: number | null
  }
  overall: number
  missedPrompts: string[]
  mistakes: { wrong: string; correct: string; skillTag: string; explanationVi: string }[]
  improvedSentences: { original: string; improved: string }[]
  feedbackVi: string
  wordCount: number
  wordsPerMinute: number
}

/** A graded talk; submit { attemptId: id } as the exercise answer. */
export type LongTurnAttempt = {
  id: number
  exerciseId: number
  transcript: string
  typed: boolean
  durationSeconds: number
  score: number
  minScore: number
  passed: boolean
  report: LongTurnReport
  createdAt: string
}
