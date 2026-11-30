import type { CourseKind } from '@/types/course'

export type RoadmapStatus =
  | 'LOCKED'
  | 'UNLOCKED'
  | 'IN_PROGRESS'
  | 'COMPLETED'

export type RoadmapCourse = {
  id: number
  title: string
  slug: string
  kind: CourseKind
  bandMin: number
  bandMax: number
  totalWords: number
  totalLessons: number
  totalTopics: number
}

export type RoadmapSummary = {
  topicsCompleted: number
  totalTopics: number
  currentBand: number | null
  wordsMastered: number
  currentStreak: number
}

export type RoadmapLesson = {
  id: number
  title: string
  slug: string
  status: RoadmapStatus
  requiredScore: number
  estimatedMinutes: number
  xpReward: number
  score: number | null
  bestScore: number | null
}

export type RoadmapTopicTrack = 'CORE' | 'VOCABULARY'

export type RoadmapTopic = {
  id: number
  title: string
  slug: string
  track: RoadmapTopicTrack
  icon?: string
  emoji: string
  color: string
  status: RoadmapStatus
  lessonsCompleted: number
  totalLessons: number
  progressPercentage: number
  lessons: RoadmapLesson[]
  /** The week's checkpoint when it can be taken early to skip the week (Task 79). */
  weekTestOutLessonId?: number | null
}

export type RoadmapBandLevel = {
  id: number
  bandScore: number
  cefrLevel: string | null
  title: string
  description: string
  status: RoadmapStatus
  progressPercentage: number
  topicsCompleted: number
  totalTopics: number
  topics: RoadmapTopic[]
  /** Why a CEFR level is locked, e.g. "Hoàn thành A1 để mở A2." (Task 81). */
  lockedReason?: string | null
  /** When the level's final checkpoint was passed (Task 86). */
  completedAt?: string | null
}

export type RoadmapResponse = {
  course: RoadmapCourse
  summary: RoadmapSummary
  bandLevels: RoadmapBandLevel[]
}
