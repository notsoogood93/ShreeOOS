import type { TranscriptWord } from "../types/transcription";

/**
 * Karaoke (Shorts-style) word highlighting, shared semantics with the
 * Writer extension's sync.py: a word is active only while it is actually
 * being pronounced (`start <= t < end`), held across micro-gaps of at
 * most 150 ms so fast speech does not flicker, and never pre-highlighted.
 */

export const MICRO_GAP_HOLD = 0.15;
export const MIN_WORD_DURATION = 0.08;

export function effectiveEnd(word: TranscriptWord): number {
  return word.end > word.start ? word.end : word.start + MIN_WORD_DURATION;
}

/** Index of the word actively pronounced at `t`, or -1 during a pause. */
export function activeWordIndex(words: TranscriptWord[], t: number): number {
  if (!words.length || !Number.isFinite(t)) return -1;
  // Binary search: last word that has started.
  let lo = 0;
  let hi = words.length - 1;
  let idx = -1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (words[mid].start <= t) {
      idx = mid;
      lo = mid + 1;
    } else {
      hi = mid - 1;
    }
  }
  if (idx < 0) return -1;
  const word = words[idx];
  if (t < effectiveEnd(word)) return idx;
  // Overlapping timings: an earlier word may still be sounding.
  const prev = words[idx - 1];
  if (prev && t < effectiveEnd(prev)) return idx - 1;
  // Micro-gap hold inside a breath; long pauses clear the highlight.
  const next = words[idx + 1];
  if (next) {
    const gap = next.start - effectiveEnd(word);
    return gap >= 0 && gap <= MICRO_GAP_HOLD && t < next.start ? idx : -1;
  }
  return t - effectiveEnd(word) < MICRO_GAP_HOLD ? idx : -1;
}

/** 0..1 progress through a word, for the active-word fill effect. */
export function wordProgress(words: TranscriptWord[], index: number, t: number): number {
  const word = words[index];
  if (!word) return 0;
  const start = word.start;
  const end = effectiveEnd(word);
  if (end <= start) return 0;
  return Math.min(1, Math.max(0, (t - start) / (end - start)));
}
