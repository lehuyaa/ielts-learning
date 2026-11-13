import { useMutation } from "@tanstack/react-query";
import { Keyboard, Loader2, Mic, MessageSquareQuote, RotateCcw, Square, Timer } from "lucide-react";
import { useEffect, useRef, useState } from "react";

import { getApiErrorMessage } from "@/api/api";
import { submitLongTurn } from "@/api/longTurn";
import { Button } from "@/components/ui/button";
import { VoiceRecorder, canRecord, microphoneError } from "@/features/pronunciation/voiceRecorder";
import { toWav16k } from "@/features/pronunciation/wav";
import { cn } from "@/lib/utils";
import type { Exercise } from "@/types/activity";
import type { LongTurnAttempt, LongTurnCard } from "@/types/longTurn";

import type { ExerciseRendererProps } from "./renderers";
import { LongTurnReportView } from "./LongTurnReport";

type Phase = "card" | "prep" | "recording" | "typing" | "grading" | "done";

const MIN_TYPED_WORDS = 15;

function cardOf(exercise: Exercise): Required<LongTurnCard> {
  const payload = exercise.payload as Partial<LongTurnCard>;
  const minSeconds = payload.minSeconds && payload.minSeconds > 0 ? payload.minSeconds : 60;
  return {
    title: payload.title ?? "",
    prompts: payload.prompts ?? [],
    phrases: payload.phrases ?? [],
    prepSeconds: payload.prepSeconds ?? 60,
    minSeconds,
    maxSeconds: Math.min(Math.max(payload.maxSeconds ?? 120, minSeconds), 180),
  };
}

function formatSeconds(seconds: number) {
  const whole = Math.max(0, Math.round(seconds));
  return `${Math.floor(whole / 60)}:${String(whole % 60).padStart(2, "0")}`;
}

/**
 * LONG_TURN (Task 89): topic card → 1 minute to prepare → talk for 1-2
 * minutes → AI feedback. Without a microphone the talk can be typed.
 */
export function LongTurnExercise({ exercise, result, onChange }: ExerciseRendererProps) {
  const card = cardOf(exercise);
  const [phase, setPhase] = useState<Phase>("card");
  const [countdown, setCountdown] = useState(card.prepSeconds);
  const [notes, setNotes] = useState("");
  const [typed, setTyped] = useState("");
  const [level, setLevel] = useState(0);
  const [elapsed, setElapsed] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState<LongTurnAttempt | null>(null);
  const [recorder] = useState(() => new VoiceRecorder({ onLevel: setLevel, onElapsed: setElapsed }));
  const startedRef = useRef(false);
  const micAvailable = canRecord();

  const grade = useMutation({
    mutationFn: (input: { audio: Blob } | { transcript: string }) => submitLongTurn(exercise.id, input),
  });

  const prepTimer = useRef(0);

  useEffect(
    () => () => {
      window.clearInterval(prepTimer.current);
      recorder.cancel();
    },
    [recorder],
  );

  async function record() {
    window.clearInterval(prepTimer.current);
    if (startedRef.current) return;
    startedRef.current = true;
    setError(null);
    setPhase("recording");
    let recording: Blob | null;
    try {
      recording = await recorder.record(card.maxSeconds);
    } catch (err) {
      setError(microphoneError(err));
      setPhase("card");
      return;
    }
    if (!recording || recording.size === 0) {
      setPhase("card");
      return;
    }
    setPhase("grading");
    try {
      const audio = await toWav16k(recording, card.maxSeconds);
      finish(await grade.mutateAsync({ audio }));
    } catch (err) {
      setError(getApiErrorMessage(err, "Không chấm được bài nói. Hãy thử lại."));
      setPhase("card");
    }
  }

  function startPrep() {
    setError(null);
    startedRef.current = false;
    if (card.prepSeconds <= 0) {
      void record();
      return;
    }
    let left = card.prepSeconds;
    setCountdown(left);
    setPhase("prep");
    window.clearInterval(prepTimer.current);
    prepTimer.current = window.setInterval(() => {
      left -= 1;
      setCountdown(left);
      if (left <= 0) void record();
    }, 1000);
  }

  async function submitTyped() {
    setError(null);
    setPhase("grading");
    try {
      finish(await grade.mutateAsync({ transcript: typed }));
    } catch (err) {
      setError(getApiErrorMessage(err, "Không chấm được bài nói. Hãy thử lại."));
      setPhase("typing");
    }
  }

  function finish(graded: LongTurnAttempt) {
    setAttempt(graded);
    setPhase("done");
    onChange({ attemptId: graded.id });
  }

  function retry() {
    setAttempt(null);
    onChange(null);
    setTyped("");
    setPhase("card");
  }

  const typedWords = typed.trim() ? typed.trim().split(/\s+/).length : 0;

  if (result && !attempt) {
    const answered = result.correctAnswer as { score?: number; minScore?: number } | undefined;
    return (
      <div className="rounded-2xl bg-muted/50 p-4 text-center">
        <p className="font-semibold">{card.title}</p>
        <p className="mt-1 text-sm text-muted-foreground">
          Bài nói đã nộp{answered?.score !== undefined ? ` · ${answered.score}/100` : ""}.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {phase !== "done" ? (
        <div className="rounded-2xl border-2 border-dashed border-primary/30 bg-primary/5 p-4 sm:p-5">
          <p className="flex items-center gap-2 text-lg font-bold">
            <MessageSquareQuote className="size-5 text-primary" /> {card.title}
          </p>
          <p className="mt-2 text-sm font-semibold text-muted-foreground">Bạn nên nói về:</p>
          <ul className="mt-1 list-disc space-y-0.5 pl-5">
            {card.prompts.map((prompt) => (
              <li key={prompt}>{prompt}</li>
            ))}
          </ul>
          {card.phrases.length > 0 ? (
            <div className="mt-3 flex flex-wrap gap-2">
              {card.phrases.map((phrase) => (
                <span className="rounded-full bg-white px-3 py-1 text-sm text-primary shadow-sm" key={phrase}>
                  {phrase}
                </span>
              ))}
            </div>
          ) : null}
        </div>
      ) : null}

      {phase === "card" ? (
        <div className="space-y-3 text-center">
          <p className="text-sm text-muted-foreground">
            {card.prepSeconds > 0 ? `${card.prepSeconds} giây chuẩn bị, sau đó ` : ""}nói {formatSeconds(card.minSeconds)}–
            {formatSeconds(card.maxSeconds)} phút. AI nhận xét độ trôi chảy, từ vựng, ngữ pháp và phát âm.
          </p>
          {micAvailable ? (
            <Button onClick={startPrep} size="lg">
              <Timer /> {card.prepSeconds > 0 ? "Bắt đầu chuẩn bị" : "Bắt đầu nói"}
            </Button>
          ) : (
            <p className="text-sm text-amber-700">Trình duyệt này không ghi âm được.</p>
          )}
          <div>
            <button
              className="inline-flex cursor-pointer items-center gap-1 text-sm text-muted-foreground underline"
              onClick={() => setPhase("typing")}
              type="button"
            >
              <Keyboard className="size-4" /> Không dùng được micro? Gõ bài nói
            </button>
          </div>
        </div>
      ) : null}

      {phase === "prep" ? (
        <div className="space-y-3 text-center">
          <p className="text-sm font-semibold text-muted-foreground">Chuẩn bị — ghi vài ý chính</p>
          <p className="text-5xl font-bold tabular-nums text-primary" aria-live="polite">
            {formatSeconds(countdown)}
          </p>
          <textarea
            aria-label="Ghi chú"
            className="h-24 w-full rounded-xl border bg-white p-3 text-sm"
            onChange={(event) => setNotes(event.target.value)}
            placeholder="Ghi chú nhanh (không bắt buộc, chỉ bạn thấy)…"
            value={notes}
          />
          <Button onClick={() => void record()} size="lg">
            <Mic /> Nói ngay
          </Button>
        </div>
      ) : null}

      {phase === "recording" ? (
        <div className="space-y-3 text-center">
          {notes.trim() ? <p className="whitespace-pre-line rounded-xl bg-muted/50 p-3 text-left text-sm">{notes}</p> : null}
          <p className="flex items-center justify-center gap-2 font-semibold text-red-600">
            <span className="size-3 animate-pulse rounded-full bg-red-500" /> Đang ghi âm
          </p>
          <p className="text-4xl font-bold tabular-nums">
            {formatSeconds(elapsed)} <span className="text-lg text-muted-foreground">/ {formatSeconds(card.maxSeconds)}</span>
          </p>
          <div className="relative h-2 overflow-hidden rounded-full bg-muted">
            <div className="h-full bg-primary transition-all" style={{ width: `${Math.min(100, (elapsed / card.maxSeconds) * 100)}%` }} />
            <span
              className="absolute top-0 h-full w-0.5 bg-emerald-600"
              style={{ left: `${(card.minSeconds / card.maxSeconds) * 100}%` }}
              title="Thời gian tối thiểu"
            />
          </div>
          <div className="mx-auto h-1.5 w-40 overflow-hidden rounded-full bg-muted">
            <div className="h-full bg-emerald-500" style={{ width: `${Math.round(level * 100)}%` }} />
          </div>
          <Button onClick={() => recorder.stop()} size="lg" variant={elapsed < card.minSeconds ? "outline" : "default"}>
            <Square /> {elapsed < card.minSeconds ? `Xong (nên nói thêm ${Math.ceil(card.minSeconds - elapsed)} giây)` : "Xong"}
          </Button>
        </div>
      ) : null}

      {phase === "typing" ? (
        <div className="space-y-2">
          <textarea
            aria-label="Bài nói"
            className="h-40 w-full rounded-xl border bg-white p-3"
            onChange={(event) => setTyped(event.target.value)}
            placeholder="Gõ lại những gì bạn sẽ nói (như đang nói, không cần hoàn hảo)…"
            value={typed}
          />
          <div className="flex flex-wrap items-center justify-between gap-2 text-sm text-muted-foreground">
            <span>
              {typedWords} từ (nói {formatSeconds(card.minSeconds)}–{formatSeconds(card.maxSeconds)} phút ≈ {card.minSeconds * 2}–
              {card.maxSeconds * 2} từ) · không có điểm phát âm khi gõ
            </span>
            <div className="flex gap-2">
              <Button onClick={() => setPhase("card")} variant="ghost">
                Quay lại
              </Button>
              <Button disabled={typedWords < MIN_TYPED_WORDS} onClick={() => void submitTyped()}>
                Chấm bài nói
              </Button>
            </div>
          </div>
        </div>
      ) : null}

      {phase === "grading" ? (
        <p className="flex items-center justify-center gap-2 py-6 text-muted-foreground">
          <Loader2 className="size-5 animate-spin" /> Đang nghe và nhận xét bài nói…
        </p>
      ) : null}

      {error ? <p className={cn("text-center text-sm text-red-600")}>{error}</p> : null}

      {phase === "done" && attempt ? (
        <div className="space-y-3">
          <LongTurnReportView attempt={attempt} card={card} />
          {!result ? (
            <div className="flex flex-wrap items-center justify-center gap-3 text-sm text-muted-foreground">
              <span>
                {attempt.passed
                  ? "Bấm Kiểm tra để nộp bài này, hoặc"
                  : `Chưa đạt ${attempt.minScore} điểm — nên nói lại trước khi bấm Kiểm tra.`}
              </span>
              <Button onClick={retry} size="sm" variant="outline">
                <RotateCcw /> Nói lại
              </Button>
            </div>
          ) : null}
        </div>
      ) : null}
    </div>
  );
}
