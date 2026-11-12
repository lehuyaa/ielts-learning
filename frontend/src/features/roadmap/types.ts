export type RoadmapLessonStatus =
  | "locked"
  | "unlocked"
  | "in-progress"
  | "completed";

export type RoadmapLesson = {
  id: string;
  title: string;
  duration: string;
  wordCount: number;
  status: RoadmapLessonStatus;
};

export type RoadmapTopic = {
  id: string | number;
  title: string;
  track?: "CORE" | "VOCABULARY";
  description: string;
  progress: number;
  icon: string;
  completedLessons: number;
  totalLessons: number;
  lessons: RoadmapLesson[];
  /** The week's checkpoint when it can be taken early (Task 79). */
  weekTestOutLessonId?: number | null;
};

export type RoadmapBand = {
  id: string;
  band: string;
  /** CEFR level such as "A1"; null for IELTS bands. */
  cefrLevel?: string | null;
  title: string;
  description: string;
  status: RoadmapLessonStatus;
  progress: number;
  lessonCount: number;
  topicCount: number;
  topics: RoadmapTopic[];
  lockedReason?: string | null;
  /** ISO date when the level's final checkpoint was passed (Task 86). */
  completedAt?: string | null;
};

export type RoadmapViewModel = {
  kind: "IELTS" | "CEFR";
  title: string;
  subtitle: string;
  topicsCompleted: number;
  totalTopics: number;
  currentBand: number | null;
  wordsMastered: number;
  currentStreak: number;
  bands: RoadmapBand[];
};
