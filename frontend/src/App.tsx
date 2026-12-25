import { useCallback, useEffect, useState } from "react";
import { WaveformCanvas } from "./components/WaveformCanvas";
import { PlayerControls } from "./components/PlayerControls";
import { OpenFile } from "./components/OpenFile";
import { TranscribePanel } from "./components/TranscribePanel";
import { useAudioPlayer } from "./hooks/useAudioPlayer";
import { fetchMetadata, fetchWaveform, uploadAudio, streamUrl, backendHealth } from "./services/api";
import { isTauri } from "./utils/isTauri";
import type { AudioMetadata, WaveformResult } from "./types/audio";

export default function App() {
  const [backendOk, setBackendOk] = useState<boolean | null>(null);
  const [fileName, setFileName] = useState<string | null>(null);
  const [audioPath, setAudioPath] = useState<string | null>(null);
  const [metadata, setMetadata] = useState<AudioMetadata | null>(null);
  const [waveform, setWaveform] = useState<WaveformResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [note, setNote] = useState<string | null>(null);

  const streamSrc = audioPath ? streamUrl(audioPath) : null;
  const player = useAudioPlayer(streamSrc);

  useEffect(() => {
    backendHealth().then(setBackendOk);
  }, []);

  const loadFromPath = useCallback(async (path: string, name?: string) => {
    setLoading(true);
    setError(null);
    setNote(null);
    try {
      const meta = await fetchMetadata(path);
      setAudioPath(path);
      setFileName(name ?? path.split(/[\\/]/).pop() ?? "audio");
      setMetadata(meta);
      try {
        const wf = await fetchWaveform(path, 800);
        setWaveform(wf);
      } catch (wfErr) {
        setWaveform(null);
        setNote(
          "Waveform unavailable — " +
            (wfErr instanceof Error ? wfErr.message : String(wfErr)) +
            " (metadata loaded; WAV works best)"
        );
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not open this file.");
      setAudioPath(null);
      setMetadata(null);
      setWaveform(null);
      setFileName(null);
    } finally {
      setLoading(false);
    }
  }, []);

  const handleNativePick = useCallback(() => {
    if (isTauri()) {
      // Tauri file dialog is wired up when the Tauri shell is built (see src-tauri).
      setError("Native file dialog will be connected when the Tauri shell is built (M1-01 pending). Use the CLI upload in dev mode.");
      return;
    }
  }, []);

  const handleBrowserFile = useCallback(async (file: File) => {
    setLoading(true);
    setError(null);
    setNote(null);
    try {
      const result = await uploadAudio(file);
      if (result.inspect_error) {
        setNote("File stored, but inspect failed: " + result.inspect_error);
      }
      await loadFromPath(result.path, result.name || file.name);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed.");
    } finally {
      setLoading(false);
    }
  }, [loadFromPath]);

  const onSeek = useCallback(
    (time: number) => {
      player.seekTo(time);
    },
    [player]
  );

  const mode = isTauri() ? ("tauri" as const) : ("browser" as const);

  return (
    <div className="app">
      <header className="app-header">
        <div className="brand">
          <span className="brand-dot" aria-hidden="true" />
          <h1>ShreeOOS</h1>
          <span className="tag">offline</span>
        </div>
        <div className="backend-status" title="Local backend">
          {backendOk === null ? (
            <span className="dot warn" aria-label="backend unknown" />
          ) : backendOk ? (
            <span className="dot ok" aria-label="backend ok" />
          ) : (
            <span className="dot down" aria-label="backend unavailable" />
          )}
          <span className="backend-label">
            {backendOk === null ? "checking…" : backendOk ? "backend running" : "backend not running"}
          </span>
        </div>
      </header>

      <main className="app-main">
        <section className="file-section">
          <OpenFile onPick={handleNativePick} onUploadNative={handleBrowserFile} loading={loading} mode={mode} />

          {fileName && <span className="filename">{fileName}</span>}

          {error && (
            <div className="banner error" role="alert">
              {error}
            </div>
          )}
          {note && (
            <div className="banner note" role="status">
              {note}
            </div>
          )}
          {backendOk === false && (
            <div className="banner error" role="alert">
              Backend is not running. Start it with <code>uvicorn main:app --host 127.0.0.1 --port 8765</code> from the
              <code> backend</code> folder (see README).
            </div>
          )}
        </section>

        <section className="player-section">
          <WaveformCanvas
            waveform={waveform}
            currentTime={player.currentTime}
            duration={player.duration}
            onSeek={onSeek}
          />
          <PlayerControls
            playing={player.playing}
            currentTime={player.currentTime}
            duration={player.duration || metadata?.duration_seconds || 0}
            onToggle={player.toggle}
            disabled={!audioPath}
          />
          {metadata && (
            <dl className="meta">
              <div>
                <dt>Format</dt>
                <dd>{metadata.format_name}</dd>
              </div>
              <div>
                <dt>Sample rate</dt>
                <dd>{metadata.sample_rate.toLocaleString()} Hz</dd>
              </div>
              <div>
                <dt>Channels</dt>
                <dd>{metadata.channels}</dd>
              </div>
              <div>
                <dt>Duration</dt>
                <dd>{metadata.duration_seconds.toFixed(2)} s</dd>
              </div>
            </dl>
          )}
        </section>

        <TranscribePanel
          audioPath={audioPath}
          fileName={fileName}
          seekTo={player.seekTo}
          currentTime={player.currentTime}
          playing={player.playing}
        />
      </main>

      <audio ref={player.audioRef} preload="metadata" playsInline aria-hidden="true" />
    </div>
  );
}
