/** Counts sentences the same way as the backend (ends with . ! ? and has a letter). */
export function countSentences(text: string) {
  return text
    .trim()
    .split(/[.!?]+(?:\s+|$)/)
    .filter((part) => /\p{L}/u.test(part)).length
}

/** Counts words like the backend: runs of letters, digits, apostrophes and hyphens. */
export function countWords(text: string) {
  return (text.match(/[\p{L}\p{N}'’-]+/gu) ?? []).length
}

/** Counts paragraphs: non-empty lines (the learner presses Enter between paragraphs). */
export function countParagraphs(text: string) {
  return text.split('\n').filter((line) => line.trim() !== '').length
}
