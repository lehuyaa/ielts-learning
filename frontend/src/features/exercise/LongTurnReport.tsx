import { ArrowRight, CheckCircle2, ChevronDown, Lightbulb, XCircle } from "lucide-react";

import { cn } from "@/lib/utils";
import type { LongTurnAttempt, LongTurnCard } from "@/types/longTurn";

function formatTime(seconds: number) {
  const whole = Math.max(0, Math.round(seconds));
  return `${Math.floor(whole / 60)}:${String(whole % 60).padStart(2, "0")}`;
}

/** Feedback on one long turn (Task 89). */
export function LongTurnReportView({ attempt, card }: { attempt: LongTurnAttempt; card: Pick<LongTurnCard, "title" | "minSeconds"> }) {
  const { report } = attempt;
  const criteria: { label: string; value: number | null; note?: string }[] = [
    { label: "Trôi chảy & mạch lạc", value: report.scores.fluencyCoherence },
    { label: "Từ vựng", value: report.scores.vocabulary },
    { label: "Ngữ pháp", value: report.scores.grammar },
    {
      label: "Phát âm",
      value: report.scores.pronunciation,
      note: attempt.typed ? "không chấm khi gõ" : report.scores.pronunciation === null ? "không ước tính được" : "ước tính theo độ rõ",
    },
  ];
  const short = !attempt.typed && card.minSeconds !== undefined && attempt.durationSeconds < card.minSeconds;

  return (
    <div className="space-y-4 rounded-2xl border bg-white p-4 sm:p-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-sm text-muted-foreground">{card.title}</p>
          <p className="flex items-center gap-2 text-2xl font-bold">
            {attempt.passed ? <CheckCircle2 className="size-6 text-emerald-600" /> : <XCircle className="size-6 text-amber-600" />}
            {attempt.score}/100
            <span className="text-sm font-normal text-muted-foreground">(cần ≥ {attempt.minScore})</span>
          </p>
        </div>
        <div className="flex gap-4 text-center text-sm">
          <div>
            <p className={cn("text-lg font-bold", short && "text-amber-600")}>
              {attempt.typed ? "—" : formatTime(attempt.durationSeconds)}
            </p>
            <p className="text-muted-foreground">thời gian nói</p>
          </div>
          <div>
            <p className="text-lg font-bold">{report.wordCount}</p>
            <p className="text-muted-foreground">từ</p>
          </div>
          {!attempt.typed ? (
            <div>
              <p className="text-lg font-bold">{report.wordsPerMinute}</p>
              <p className="text-muted-foreground">từ/phút</p>
            </div>
          ) : null}
        </div>
      </div>

      {report.feedbackVi ? <p className="rounded-xl bg-primary/5 p-3">{report.feedbackVi}</p> : null}

      <div className="grid gap-3 sm:grid-cols-2">
        {criteria.map((item) => (
          <div key={item.label}>
            <div className="flex items-baseline justify-between text-sm">
              <span className="font-semibold">{item.label}</span>
              <span className="text-muted-foreground">
                {item.value === null ? item.note : `${item.value}/10`}
                {item.value !== null && item.note ? <span className="ml-1 text-xs">· {item.note}</span> : null}
              </span>
            </div>
            <div className="mt-1 h-2 overflow-hidden rounded-full bg-muted">
              <div
                className={cn("h-full rounded-full", (item.value ?? 0) >= 7 ? "bg-emerald-500" : (item.value ?? 0) >= 5 ? "bg-amber-400" : "bg-red-400")}
                style={{ width: `${(item.value ?? 0) * 10}%` }}
              />
            </div>
          </div>
        ))}
      </div>

      {short ? (
        <p className="text-sm text-amber-700">
          Bạn nói chưa đủ {formatTime(card.minSeconds ?? 60)} phút nên điểm trôi chảy bị giới hạn. Hãy kể thêm chi tiết và ví dụ.
        </p>
      ) : null}
      {!attempt.typed && report.wordsPerMinute > 0 && report.wordsPerMinute < 80 ? (
        <p className="text-sm text-muted-foreground">Tốc độ tự nhiên khoảng 100–140 từ/phút; nói thành cụm ý ngắn sẽ giúp bạn ít ngập ngừng hơn.</p>
      ) : null}

      {report.missedPrompts.length > 0 ? (
        <div className="text-sm">
          <p className="font-semibold">Bạn chưa nói về:</p>
          <ul className="list-disc pl-5 text-muted-foreground">
            {report.missedPrompts.map((prompt) => (
              <li key={prompt}>{prompt}</li>
            ))}
          </ul>
        </div>
      ) : null}

      {report.mistakes.length > 0 ? (
        <div>
          <p className="mb-2 font-semibold">Lỗi cần sửa</p>
          <ul className="space-y-2">
            {report.mistakes.map((mistake, index) => (
              <li className="rounded-xl bg-muted/40 p-3 text-sm" key={`${mistake.wrong}-${index}`}>
                <span className="text-red-600 line-through">{mistake.wrong}</span>
                <ArrowRight className="mx-1.5 inline size-3.5 text-muted-foreground" />
                <span className="font-semibold text-emerald-700">{mistake.correct}</span>
                {mistake.explanationVi ? <p className="mt-1 text-muted-foreground">{mistake.explanationVi}</p> : null}
              </li>
            ))}
          </ul>
        </div>
      ) : null}

      {report.improvedSentences.length > 0 ? (
        <div>
          <p className="mb-2 flex items-center gap-1.5 font-semibold">
            <Lightbulb className="size-4 text-amber-500" /> Nói tự nhiên hơn
          </p>
          <ul className="space-y-2 text-sm">
            {report.improvedSentences.map((item) => (
              <li className="rounded-xl border p-3" key={item.original}>
                <p className="text-muted-foreground">{item.original}</p>
                <p className="mt-1 font-semibold">{item.improved}</p>
              </li>
            ))}
          </ul>
        </div>
      ) : null}

      <details className="group text-sm">
        <summary className="flex cursor-pointer list-none items-center gap-1 font-semibold text-primary">
          <ChevronDown className="size-4 transition-transform group-open:rotate-180" />
          {attempt.typed ? "Bài bạn đã gõ" : "Máy nghe được bạn nói"}
        </summary>
        <p className="mt-2 whitespace-pre-line rounded-xl bg-muted/40 p-3">{attempt.transcript}</p>
      </details>
    </div>
  );
}
