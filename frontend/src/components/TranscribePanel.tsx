import { useCallback, useEffect, useMemo, useRef, useState, type CSSProperties } from "react";
import { createTranscriptionJob, fetchModelStatus, fetchTranscriptionJob, fetchTranscript } from "../services/api";
import type { TranscriptionJob, Transcript } from "../types/transcription";
import { activeWordIndex, wordProgress } from "../utils/karaoke";

interface Props {
  audioPath: string | null;
  fileName: string | null;
  seekTo: (time: number) => void;
  /** Playback position in seconds — drives the karaoke word highlight. */
  currentTime: number;
  playing: boolean;
}

const POLL_MS = 1000;

function formatTime(seconds: number): string {
  if (!Number.isFinite(seconds) || seconds < 0) return "0:00";
  const total = Math.floor(seconds);
  const m = Math.floor(total / 60);
  const s = total % 60;
  return `${m}:${s.toString().padStart(2, "0")}`;
}

export function TranscribePanel({ audioPath, fileName, seekTo, currentTime, playing }: Props) {
  const [job, setJob] = useState<TranscriptionJob | null>(null);
  const [transcript, setTranscript] = useState<Transcript | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [modelNote, setModelNote] = useState<string | null>(null);
  const pollTimer = useRef<number | null>(null);
  const captionRef = useRef<HTMLParagraphElement | null>(null);
  const wordRefs = useRef<Array<HTMLButtonElement | null>>([]);

  // Shorts-style karaoke: exactly the word being pronounced is lit.
  const activeIndex = useMemo(
    () => (transcript ? activeWordIndex(transcript.words, currentTime) : -1),
    [transcript, currentTime]
  );

  // Keep the active word centred in the caption box while playing.
  useEffect(() => {
    if (!playing || activeIndex < 0) return;
    const box = captionRef.current;
    const el = wordRefs.current[activeIndex];
    if (!box || !el) return;
    box.scrollTop = Math.max(0, el.offsetTop - box.clientHeight / 2 + el.clientHeight / 2);
  }, [activeIndex, playing]);

  // Surface first-run model state honestly — transcription requires a one-time download.
  useEffect(() => {
    fetchModelStatus()
      .then((s) => {
        if (s && !s.installed) setModelNote(s.message);
      })
      .catch(() => setModelNote(null));
  }, []);

  const stopPolling = useCallback(() => {
    if (pollTimer.current !== null) {
      window.clearInterval(pollTimer.current);
      pollTimer.current = null;
    }
  }, []);

  const poll = useCallback(
    (jobId: string) => {
      stopPolling();
      pollTimer.current = window.setInterval(async () => {
        try {
          const j = await fetchTranscriptionJob(jobId);
          setJob(j);
          if (j.status === "complete") {
            stopPolling();
            try {
              const t = await fetchTranscript(jobId);
              setTranscript(t);
            } catch (e) {
              setError(e instanceof Error ? e.message : "Could not load transcript.");
            }
          } else if (j.status === "failed") {
            stopPolling();
          }
        } catch {
          // transient network hiccup; keep polling
        }
      }, POLL_MS);
    },
    [stopPolling]
  );

  useEffect(() => stopPolling, [stopPolling]);

  // Reset when a different file is loaded
  useEffect(() => {
    stopPolling();
    setJob(null);
    setTranscript(null);
    setError(null);
    setBusy(false);
  }, [audioPath, stopPolling]);

  const start = useCallback(async () => {
    if (!audioPath) return;
    setBusy(true);
    setError(null);
    setTranscript(null);
    setJob(null);
    try {
      const created = await createTranscriptionJob(audioPath, fileName ?? undefined);
      setJob({
        job_id: created.job_id,
        audio_path: audioPath,
        name: fileName ?? null,
        status: "queued",
        progress: 0,
        detected_language: null,
        duration_seconds: null,
        segments_count: 0,
        words_count: 0,
        error: null,
        created_at: created.created_at ?? new Date().toISOString(),
        updated_at: created.created_at ?? new Date().toISOString(),
      });
      poll(created.job_id);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not start transcription.");
      setBusy(false);
    }
  }, [audioPath, fileName, poll]);

  const inFlight = job !== null && (job.status === "queued" || job.status === "processing");

  return (
    <section className="transcribe-panel" aria-label="Transcription">
      <div className="transcribe-head">
        <h2>Transcribe</h2>
        {audioPath ? (
          <button type="button" className="transcribe-btn" onClick={start} disabled={busy || inFlight}>
            {inFlight ? "Transcribing…" : job?.status === "complete" ? "Re-transcribe" : "Transcribe"}
          </button>
        ) : (
          <span className="transcribe-hint">Open an audio file to transcribe</span>
        )}
      </div>

      {modelNote && (
        <div className="banner note" role="status">
          {modelNote}
        </div>
      )}

      {error && (
        <div className="banner error" role="alert">
          {error}
        </div>
      )}

      {job && (
        <div className="job">
          <div className="job-status-row">
            <span className={`job-status job-status-${job.status}`}>{job.status}</span>
            {job.detected_language && <span className="job-lang">language: {job.detected_language}</span>}
            {job.words_count > 0 && <span className="job-words">{job.words_count} words</span>}
          </div>

          {job.status === "processing" && (
            <div
              className="progress"
              role="progressbar"
              aria-valuemin={0}
              aria-valuemax={100}
              aria-valuenow={Math.round(job.progress * 100)}
            >
              <div className="progress-fill" style={{ width: `${Math.round(job.progress * 100)}%` }} />
            </div>
          )}

          {job.status === "failed" && job.error && (
            <div className="banner error" role="alert">
              {job.error}
            </div>
          )}
        </div>
      )}

      {transcript && (
        <div className="transcript" aria-label="Transcript">
          <div className="transcript-meta">
            <span>{transcript.segments_count} segments</span>
            <span>{transcript.words_count} words</span>
            <span>{playing ? "▶ highlighting as the audio plays — click a word to seek" : "press play to highlight each word as it is spoken"}</span>
          </div>
          <p className="transcript-caption" ref={captionRef} aria-label="Transcript with live word highlighting">
            {transcript.words.map((w, i) => {
              const isActive = i === activeIndex;
              const isSpoken = activeIndex >= 0 && i < activeIndex;
              const fill = isActive ? Math.round(wordProgress(transcript.words, i, currentTime) * 100) : 0;
              return (
                <button
                  key={i}
                  ref={(el) => {
                    wordRefs.current[i] = el;
                  }}
                  type="button"
                  className={
                    "kw-word" + (isActive ? " kw-active" : "") + (isSpoken ? " kw-spoken" : "")
                  }
                  style={isActive ? ({ "--kw-fill": `${fill}%` } as CSSProperties) : undefined}
                  onClick={() => seekTo(w.start)}
                  title={`Seek to ${formatTime(w.start)}`}
                  aria-current={isActive ? "true" : undefined}
                >
                  {w.text}
                </button>
              );
            })}
          </p>
        </div>
      )}
    </section>
  );
}
