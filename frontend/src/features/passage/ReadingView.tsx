import { BookOpenText } from "lucide-react";

import { AudioButton } from "@/features/exercise/AudioButton";
import type { PassageCard, PassageGenre } from "@/types/passage";

import { TappableText } from "./TappableText";

const genreLabel: Record<PassageGenre, string> = {
  DIALOGUE: "Hội thoại",
  MESSAGE: "Tin nhắn",
  EMAIL: "Email",
  NOTICE: "Thông báo",
  MENU: "Thực đơn",
  SCHEDULE: "Lịch trình",
  ARTICLE: "Bài viết",
  PROFILE: "Hồ sơ",
  MONOLOGUE: "Bài nói",
  REVIEW: "Bài đánh giá",
  AD: "Quảng cáo",
  RULES: "Nội quy",
  ANNOUNCEMENT: "Thông báo (nghe)",
  TALK: "Bài nói chuyện",
  PODCAST: "Podcast",
  VOICEMAIL: "Tin nhắn thoại",
  REPORT: "Báo cáo",
  BLOG: "Blog",
  GUIDE: "Hướng dẫn",
};

/** The text's paragraphs (non-empty lines). */
function paragraphsOf(text: string) {
  return text.split("\n").map((line) => line.trim()).filter(Boolean);
}

/** A READING passage with tap-to-translate words. */
export function ReadingView({
  passage,
  tapToTranslate = true,
  readAloud = false,
  paragraphLabels = false,
}: {
  passage: PassageCard;
  tapToTranslate?: boolean;
  readAloud?: boolean;
  /** Letters the paragraphs A, B, C… for matching headings (Task 91). */
  paragraphLabels?: boolean;
}) {
  return (
    <div>
      <div className="mb-3 flex flex-wrap items-center gap-2 text-xs font-semibold text-muted-foreground">
        <BookOpenText className="size-4 text-primary" />
        <span className="uppercase">{genreLabel[passage.genre] ?? passage.genre}</span>
        <span>· {passage.wordCount} từ</span>
        {tapToTranslate ? <span className="font-normal">· Chạm vào từ để xem nghĩa</span> : null}
        {readAloud || passage.audioUrl ? (
          <AudioButton audioUrl={passage.audioUrl ?? undefined} className="ml-auto" fallbackText={passage.bodyText} label="Nghe đọc" size="sm" />
        ) : null}
      </div>
      <div className="rounded-2xl bg-amber-50/60 p-4 text-lg leading-relaxed sm:p-5">
        {paragraphLabels ? (
          <div className="space-y-4">
            {paragraphsOf(passage.bodyText).map((paragraph, index) => (
              <div className="flex gap-3" key={index}>
                <span
                  aria-label={`Đoạn ${String.fromCharCode(65 + index)}`}
                  className="mt-1 flex size-7 shrink-0 items-center justify-center rounded-lg bg-primary text-sm font-bold text-primary-foreground"
                >
                  {String.fromCharCode(65 + index)}
                </span>
                <p className="min-w-0 flex-1">
                  {tapToTranslate ? <TappableText passageId={passage.id} text={paragraph} /> : paragraph}
                </p>
              </div>
            ))}
          </div>
        ) : tapToTranslate ? (
          <TappableText passageId={passage.id} text={passage.bodyText} />
        ) : (
          <p className="whitespace-pre-line">{passage.bodyText}</p>
        )}
      </div>
    </div>
  );
}
