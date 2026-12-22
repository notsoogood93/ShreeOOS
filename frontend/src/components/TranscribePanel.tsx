import { useCallback, useEffect, useRef, useState } from "react";
import { createTranscriptionJob, fetchModelStatus, fetchTranscriptionJob, fetchTranscript } from "../services/api";
import type { TranscriptionJob, Transcript } from "../types/transcription";

interface Props {
  audioPath: string | null;
  fileName: string | null;
  seekTo: (time: number) => void;
}

const POLL_MS = 1000;

function formatTime(seconds: number): string {
  if (!Number.isFinite(seconds) || seconds < 0) return "0:00";
  const total = Math.floor(seconds);
  const m = Math.floor(total / 60);
  const s = total % 60;
  return `${m}:${s.toString().padStart(2, "0")}`;
}

export function TranscribePanel({ audioPath, fileName, seekTo }: Props) {
  const [job, setJob] = useState<TranscriptionJob | null>(null);
  const [transcript, setTranscript] = useState<Transcript | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [modelNote, setModelNote] = useState<string | null>(null);
  const pollTimer = useRef<number | null>(null);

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
          </div>
          <ol className="transcript-words">
            {transcript.words.map((w, i) => (
              <li key={i} className="transcript-word">
                <span className="tw-time">{formatTime(w.start)}</span>
                <button
                  type="button"
                  className="tw-text"
                  onClick={() => seekTo(w.start)}
                  title={`Seek to ${formatTime(w.start)}`}
                >
                  {w.text}
                </button>
                {w.confidence !== null && (
                  <span className="tw-conf" title="Word confidence">
                    {Math.round(w.confidence * 100)}%
                  </span>
                )}
              </li>
            ))}
          </ol>
        </div>
      )}
    </section>
  );
}
