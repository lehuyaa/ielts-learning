import { Award, BookOpen, CheckCircle2, Lock } from "lucide-react";

import { RoadmapTopicCard } from "@/features/roadmap/RoadmapTopicCard";
import type {
  RoadmapBand,
  RoadmapLessonStatus,
} from "@/features/roadmap/types";
import { cn } from "@/lib/utils";

type RoadmapBandSectionProps = {
  band: RoadmapBand;
  isLast: boolean;
};

export function RoadmapBandSection({ band, isLast }: RoadmapBandSectionProps) {
  const isLocked = band.status === "locked";
  const coreTopics = band.topics.filter((topic) => topic.track !== "VOCABULARY");
  const vocabularyTopics = band.topics.filter(
    (topic) => topic.track === "VOCABULARY",
  );

  return (
    <section className="relative z-10 py-2">
      <BandNode
        band={band.band}
        cefrLevel={band.cefrLevel ?? null}
        title={band.title}
        status={band.completedAt ? "Đã hoàn thành" : bandStatusLabel(band.status)}
        statusVariant={band.completedAt ? "completed" : band.status}
        completedAt={band.completedAt ?? null}
        topicCount={band.topicCount}
        lockedReason={band.lockedReason ?? null}
      />

      {coreTopics.length > 0 ? (
        <div className="mx-auto mb-2 mt-4 grid max-w-2xl gap-3 md:grid-cols-2">
          {coreTopics.map((topic) => (
            <RoadmapTopicCard isLocked={isLocked} key={topic.id} topic={topic} />
          ))}
        </div>
      ) : null}

      {vocabularyTopics.length > 0 ? (
        <div className="mx-auto mb-2 mt-6 max-w-2xl">
          <div className="mb-3 flex items-center justify-center gap-2 rounded-xl bg-white/80 px-3 py-2 text-center">
            <BookOpen className="size-4 text-emerald-600" aria-hidden="true" />
            <h3 className="text-sm font-bold text-foreground">
              Vocabulary library
            </h3>
            <span className="text-xs text-muted-foreground">
              · học tự do theo chủ đề, luôn mở
            </span>
          </div>
          <div className="grid gap-3 md:grid-cols-2">
            {vocabularyTopics.map((topic) => (
              // Library topics are never locked, even when the level is.
              <RoadmapTopicCard isLocked={false} key={topic.id} topic={topic} />
            ))}
          </div>
        </div>
      ) : null}

      {!isLast ? <ConnectorDots isActive={!isLocked} /> : null}
    </section>
  );
}

function bandStatusLabel(status: RoadmapLessonStatus) {
  switch (status) {
    case "completed":
      return "Complete";
    case "in-progress":
    case "unlocked":
      return "In Progress";
    case "locked":
    default:
      return "Locked";
  }
}

type BandNodeProps = {
  band: string;
  cefrLevel: string | null;
  title: string;
  status: string;
  statusVariant: RoadmapLessonStatus;
  topicCount: number;
  lockedReason: string | null;
  completedAt: string | null;
};

function BandNode({
  band,
  cefrLevel,
  title,
  status,
  statusVariant,
  topicCount,
  lockedReason,
  completedAt,
}: BandNodeProps) {
  const isLocked = statusVariant === "locked";
  const isComplete = statusVariant === "completed";
  const color = getBandColor(band, cefrLevel);

  return (
    <div className="flex justify-center">
      <div
        className={cn(
          "flex items-center gap-3 rounded-2xl border px-6 py-3",
          isLocked
            ? "border-border bg-muted/30"
            : `${color.border} ${color.bg} transition-shadow hover:shadow-md`,
        )}
      >
        {isLocked ? (
          <Lock className="size-5 text-muted-foreground" aria-hidden="true" />
        ) : isComplete ? (
          <CheckCircle2 className="size-5 text-emerald-500" aria-hidden="true" />
        ) : (
          <span
            className={cn("size-5 rounded-full bg-gradient-to-br", color.dot)}
            aria-hidden="true"
          />
        )}

        <div className="text-left">
          <h2
            className={cn(
              "text-sm font-bold tracking-normal",
              isLocked ? "text-muted-foreground" : "text-foreground",
            )}
          >
            {cefrLevel ? title : `Band ${band}`}
          </h2>
          <p className="text-xs text-muted-foreground">
            {isLocked ? (lockedReason ?? "Complete previous band") : `${topicCount} topics`}
          </p>
          {completedAt ? (
            // The level's final checkpoint is passed (Task 86).
            <p className="mt-0.5 flex items-center gap-1 text-xs font-semibold text-emerald-700">
              <Award className="size-3.5" aria-hidden="true" />
              Hoàn thành {cefrLevel ?? `Band ${band}`} ngày {formatCompletedDate(completedAt)}
            </p>
          ) : null}
          {!isLocked && lockedReason ? (
            // The level is open (its vocabulary topics are) but its weeks are not.
            <p className="mt-0.5 flex items-center gap-1 text-xs text-muted-foreground">
              <Lock className="size-3" aria-hidden="true" />
              {lockedReason}
            </p>
          ) : null}
        </div>

        <span
          className={cn(
            "rounded-full px-2 py-0.5 text-xs font-semibold",
            isLocked ? "bg-muted text-muted-foreground" : color.badge,
          )}
        >
          {status}
        </span>
      </div>
    </div>
  );
}

function formatCompletedDate(iso: string) {
  return new Date(iso).toLocaleDateString("vi-VN", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
  });
}

function ConnectorDots({ isActive }: { isActive: boolean }) {
  return (
    <div className="flex justify-center">
      <div className="flex flex-col items-center gap-1 py-2">
        {[0, 1, 2].map((dot) => (
          <span
            className={cn(
              "size-1.5 rounded-full",
              isActive ? "bg-primary/40" : "bg-muted",
            )}
            key={dot}
          />
        ))}
      </div>
    </div>
  );
}

// CEFR levels (e.g. "A1 Foundation") are labelled by their title and use the
// green palette; IELTS bands are coloured by score.
function getBandColor(band: string, cefrLevel: string | null) {
  const numericBand = Number.parseFloat(band);

  if (cefrLevel) {
    return {
      bg: "bg-emerald-50",
      border: "border-emerald-200",
      dot: "from-emerald-400 to-teal-500",
      badge: "bg-emerald-100 text-emerald-700",
    };
  }

  if (numericBand < 6) {
    return {
      bg: "bg-slate-50",
      border: "border-slate-200",
      dot: "from-slate-400 to-slate-500",
      badge: "bg-slate-100 text-slate-600",
    };
  }

  if (numericBand < 7) {
    return {
      bg: "bg-blue-50",
      border: "border-blue-200",
      dot: "from-blue-400 to-indigo-500",
      badge: "bg-blue-100 text-blue-700",
    };
  }

  if (numericBand < 8) {
    return {
      bg: "bg-indigo-50",
      border: "border-indigo-200",
      dot: "from-indigo-500 to-violet-600",
      badge: "bg-indigo-100 text-indigo-700",
    };
  }

  return {
    bg: "bg-purple-50",
    border: "border-purple-200",
    dot: "from-violet-500 to-purple-700",
    badge: "bg-purple-100 text-purple-700",
  };
}

