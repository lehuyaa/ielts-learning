import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { ArrowLeft, ArrowRight, CheckCircle2, Rocket, XCircle } from "lucide-react";
import { useState } from "react";
import { Link, useParams } from "react-router-dom";

import { answerTestOut, finishTestOut, getTestOut, startTestOut } from "@/api/activity";
import { getApiErrorMessage } from "@/api/api";
import { ErrorState } from "@/components/state/ErrorState";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { ExerciseFeedback } from "@/features/exercise/ExerciseFeedback";
import { ExerciseRenderer } from "@/features/exercise/renderers";
import { cn } from "@/lib/utils";
import type { AnswerResult, ExerciseAnswer, FinishTestOutResponse, TestOutDetail, TestOutInfo, TestOutResponse } from "@/types/activity";

const unavailableText: Record<NonNullable<TestOutInfo["reason"]>, string> = {
  COMPLETED: "Bạn đã hoàn thành bài này rồi.",
  CHECKPOINT: "Bài kiểm tra cuối tuần không làm kiểm tra nhanh được.",
  NOT_ENOUGH_ITEMS: "Bài này chưa có đủ câu hỏi để kiểm tra nhanh.",
};

/** Quick test to skip a lesson the learner already knows (Task 78). */
export function TestOutPage() {
  const lessonId = Number(useParams().lessonId);
  const queryClient = useQueryClient();
  const queryKey = ["test-out", lessonId];
  const query = useQuery({ queryKey, queryFn: () => getTestOut(lessonId), enabled: lessonId > 0 });
  const [finished, setFinished] = useState<FinishTestOutResponse | null>(null);
  const start = useMutation({
    mutationFn: () => startTestOut(lessonId),
    onSuccess: (data: TestOutResponse) => queryClient.setQueryData(queryKey, data),
  });

  function onFinished(result: FinishTestOutResponse) {
    setFinished(result);
    void queryClient.invalidateQueries({ queryKey: ["lesson-activities"] });
    void queryClient.invalidateQueries({ queryKey: ["roadmap"] });
    void queryClient.invalidateQueries({ queryKey: ["foundation"] });
    void queryClient.invalidateQueries({ queryKey: ["mistakes"] });
  }

  const data = query.data;
  const test = finished?.testOut ?? data?.testOut ?? null;

  return (
    <div className="min-h-screen bg-[#f8f8ff] text-foreground">
      <header className="sticky top-0 z-20 border-b bg-white/90 backdrop-blur">
        <div className="mx-auto flex max-w-3xl items-center gap-3 px-4 py-3">
          <Link aria-label="Quay lại bài học" className="grid size-10 place-items-center rounded-full hover:bg-muted" to={`/lessons/${lessonId}/learn`}>
            <ArrowLeft className="size-5" />
          </Link>
          <h1 className="truncate text-base font-bold tracking-normal">Kiểm tra nhanh{data ? `: ${data.lesson.title}` : ""}</h1>
        </div>
      </header>
      <main className="mx-auto max-w-3xl px-4 py-6 sm:py-8">
        {query.isLoading ? <Skeleton className="h-80 rounded-3xl" /> : null}
        {query.error ? (
          <ErrorState
            actionHref="/roadmap"
            actionLabel="Về lộ trình"
            description={getApiErrorMessage(query.error, "Không mở được bài kiểm tra.")}
            onRetry={() => void query.refetch()}
            title="Không mở được kiểm tra nhanh"
          />
        ) : null}
        {data && !test ? (
          <Intro
            error={start.error ? getApiErrorMessage(start.error, "Không bắt đầu được.") : null}
            info={data.info}
            lessonId={lessonId}
            onStart={() => start.mutate()}
            starting={start.isPending}
          />
        ) : null}
        {test && test.status === "IN_PROGRESS" ? <Runner key={test.id} onFinished={onFinished} test={test} /> : null}
        {test && test.status !== "IN_PROGRESS" ? <Result lessonId={lessonId} nextLessonId={finished?.nextLessonId ?? null} test={test} /> : null}
      </main>
    </div>
  );
}

function Intro({ info, lessonId, onStart, starting, error }: { info: TestOutInfo; lessonId: number; onStart: () => void; starting: boolean; error: string | null }) {
  return (
    <section className="rounded-3xl border bg-white p-6 text-center shadow-sm sm:p-8">
      <Rocket className="mx-auto size-10 text-primary" />
      <h2 className="mt-3 text-2xl font-bold tracking-normal">Bạn đã biết bài này?</h2>
      <p className="mx-auto mt-2 max-w-md text-muted-foreground">
        Làm {info.itemCount} câu lấy từ bài học (ngữ pháp, từ vựng, phát âm, nghe). Đạt từ {info.passScore} điểm là bài được tính hoàn thành và mở bài
        tiếp theo. Mỗi bài chỉ làm được 1 lần mỗi ngày; câu sai sẽ vào sổ lỗi để ôn.
      </p>
      {info.available ? (
        <Button className="mt-6" disabled={starting} onClick={onStart} size="lg">
          {starting ? "Đang chuẩn bị…" : "Bắt đầu kiểm tra"}
        </Button>
      ) : (
        <p className="mt-6 text-sm font-semibold text-muted-foreground">{info.reason ? unavailableText[info.reason] : "Bài này không làm kiểm tra nhanh được."}</p>
      )}
      {error ? <p className="mt-3 text-sm text-red-600">{error}</p> : null}
      <div className="mt-4">
        <Link className="text-sm font-semibold text-primary hover:underline" to={`/lessons/${lessonId}/learn`}>
          Thôi, học bài bình thường
        </Link>
      </div>
    </section>
  );
}

function Runner({ test, onFinished }: { test: TestOutDetail; onFinished: (result: FinishTestOutResponse) => void }) {
  const exercises = test.exercises;
  const [results, setResults] = useState(() => new Map(test.answers.map((answer) => [answer.exerciseId, answer])));
  const firstOpen = exercises.findIndex((exercise) => !results.has(exercise.id));
  const [index, setIndex] = useState(firstOpen === -1 ? exercises.length - 1 : firstOpen);
  const [draft, setDraft] = useState<ExerciseAnswer | null>(null);
  const answer = useMutation({
    mutationFn: (input: { exerciseId: number; answer: ExerciseAnswer }) => answerTestOut(test.id, input),
    onSuccess: (result: AnswerResult) => setResults((current) => new Map(current).set(result.exerciseId, result)),
  });
  const finish = useMutation({ mutationFn: () => finishTestOut(test.id), onSuccess: onFinished });

  const exercise = exercises[index];
  const result = exercise ? results.get(exercise.id) : undefined;
  const last = index >= exercises.length - 1;

  function check() {
    if (!exercise || !draft || result || answer.isPending) return;
    answer.mutate({ exerciseId: exercise.id, answer: draft });
  }

  function next() {
    if (last) {
      finish.mutate();
      return;
    }
    setDraft(null);
    setIndex(index + 1);
  }

  if (!exercise) return null;
  return (
    <div>
      <div aria-hidden="true" className="mb-4 flex gap-1.5">
        {exercises.map((item, i) => {
          const itemResult = results.get(item.id);
          return (
            <span
              className={cn(
                "h-2 flex-1 rounded-full",
                itemResult?.isCorrect && "bg-emerald-500",
                itemResult && !itemResult.isCorrect && (itemResult.scoreRatio > 0 ? "bg-amber-400" : "bg-red-400"),
                !itemResult && (i === index ? "bg-primary" : "bg-muted"),
              )}
              key={item.id}
            />
          );
        })}
      </div>
      <section className="rounded-3xl border bg-white p-5 shadow-sm sm:p-7">
        <p className="mb-5 text-center text-lg font-semibold">{exercise.prompt}</p>
        <ExerciseRenderer exercise={exercise} key={exercise.id} onChange={setDraft} onSubmit={check} result={result} />
      </section>
      {result ? <ExerciseFeedback exercise={exercise} result={result} /> : null}
      {answer.error ? <p className="mt-3 text-center text-sm text-red-600">{getApiErrorMessage(answer.error, "Không gửi được câu trả lời.")}</p> : null}
      {finish.error ? <p className="mt-3 text-center text-sm text-red-600">{getApiErrorMessage(finish.error, "Không chấm được bài. Hãy thử lại.")}</p> : null}
      <div className="mt-6 flex items-center justify-between gap-3">
        <span className="text-sm text-muted-foreground">
          Câu {index + 1}/{exercises.length} · cần {test.passScore} điểm
        </span>
        {result ? (
          <Button disabled={finish.isPending} onClick={next}>
            {last ? (finish.isPending ? "Đang chấm…" : "Xem kết quả") : "Tiếp tục"} <ArrowRight className="size-4" />
          </Button>
        ) : (
          <Button disabled={!draft || answer.isPending} onClick={check}>
            Kiểm tra
          </Button>
        )}
      </div>
    </div>
  );
}

function Result({ test, lessonId, nextLessonId }: { test: TestOutDetail; lessonId: number; nextLessonId: number | null }) {
  const passed = test.status === "PASSED";
  const correct = test.answers.filter((answer) => answer.isCorrect).length;
  return (
    <section className="rounded-3xl border bg-white p-6 text-center shadow-sm sm:p-8">
      {passed ? <CheckCircle2 className="mx-auto size-12 text-emerald-600" /> : <XCircle className="mx-auto size-12 text-amber-500" />}
      <p className="mt-3 text-5xl font-bold tracking-normal">{test.score ?? 0}</p>
      <p className="mt-1 text-muted-foreground">
        {correct}/{test.exercises.length} câu đúng · cần {test.passScore}
      </p>
      <h2 className="mt-4 text-xl font-bold tracking-normal">{passed ? "Bạn đã qua bài này!" : "Chưa đủ điểm để bỏ qua bài"}</h2>
      <p className="mx-auto mt-2 max-w-md text-sm text-muted-foreground">
        {passed
          ? `Bài học được tính hoàn thành${test.xpAwarded ? ` (+${test.xpAwarded} XP)` : ""}. Câu sai (nếu có) đã vào sổ lỗi để ôn.`
          : "Hãy học bài này như bình thường. Câu sai đã vào sổ lỗi; ngày mai bạn có thể kiểm tra nhanh lại."}
      </p>
      <div className="mt-6 flex flex-wrap justify-center gap-3">
        {passed ? (
          <>
            <Button asChild>
              <Link to={nextLessonId ? `/lessons/${nextLessonId}/learn` : "/roadmap"}>
                {nextLessonId ? "Học bài tiếp theo" : "Về lộ trình"} <ArrowRight className="size-4" />
              </Link>
            </Button>
            <Button asChild variant="outline">
              <Link to={`/lessons/${lessonId}/learn`}>Vẫn xem lại bài này</Link>
            </Button>
          </>
        ) : (
          <Button asChild>
            <Link to={`/lessons/${lessonId}/learn`}>Vào học bài này</Link>
          </Button>
        )}
      </div>
    </section>
  );
}
