export type WritingContent = {
  promptVi: string
  promptEn?: string
  frame?: string[]
  minSentences?: number
  maxSentences?: number
  /** Word-count prompts (B1, Task 90) instead of sentences. */
  minWords?: number
  maxWords?: number
  /** Expected paragraphs, e.g. introduction, body 1, body 2, conclusion. */
  paragraphPlan?: ParagraphStep[]
  targetGrammar?: string[]
  targetVocabulary?: string[]
}

export type ParagraphStep = {
  title: string
  hintVi?: string
  frame?: string[]
}

export type WritingMistake = {
  /** UTF-16 offsets in the graded text; -1 when not found. */
  start: number
  end: number
  /** 1-based paragraph of the mistake; 0 when unknown. */
  paragraph?: number
  wrong: string
  correct: string
  skillTag: string
  explanationVi: string
}

export type WritingReport = {
  scores: { taskAchievement: number; grammar: number; vocabulary: number; coherence: number }
  overall: number
  correctedText: string
  mistakes: WritingMistake[]
  usedTargets: { grammar: string[]; vocabulary: string[] }
  feedbackVi: string
  rewriteRequired: boolean
  /** One comment per paragraph for paragraph tasks (Task 90). */
  paragraphNotes?: { paragraph: number; commentVi: string }[]
  wordCount?: number
  paragraphCount?: number
}

export type WritingSubmission = {
  id: number
  activityId: number
  text: string
  status: 'GRADED' | 'REWRITE_REQUIRED' | 'COMPLETED'
  score: number
  passed: boolean
  passScore: number
  report: WritingReport
  rewriteText: string | null
  rewriteCount: number
  rewriteReport: WritingReport | null
  modelAnswer: string
  completedAt: string | null
  createdAt: string
}
