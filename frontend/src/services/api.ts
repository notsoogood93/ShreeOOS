import type { AudioMetadata, WaveformResult, UploadResult } from "../types/audio";

/**
 * Backend connection.
 * - Dev/preview (browser): VITE_BACKEND_URL is empty → relative URLs, proxied
 *   by the Vite dev server to 127.0.0.1:8765.
 * - Tauri production build: VITE_BACKEND_URL is set to
 *   "http://127.0.0.1:8765" at build time (the webview runs on the same machine
 *   as the backend).
 *
 * No external hosts are contacted, ever.
 */
const RUNTIME_BACKEND_URL = (import.meta.env.VITE_BACKEND_URL ?? "").replace(/\/$/, "");

const BASE = RUNTIME_BACKEND_URL;

async function parseError(resp: Response): Promise<string> {
  try {
    const body = await resp.json();
    if (body?.detail?.error) return body.detail.error;
    if (body?.detail) return String(body.detail);
    if (body?.error) return String(body.error);
    return `Request failed (${resp.status})`;
  } catch {
    return `Request failed (${resp.status})`;
  }
}

export async function fetchMetadata(path: string): Promise<AudioMetadata> {
  const resp = await fetch(`${BASE}/api/v1/audio/metadata?path=${encodeURIComponent(path)}`);
  if (!resp.ok) throw new Error(await parseError(resp));
  return resp.json();
}

export async function fetchWaveform(path: string, width = 800): Promise<WaveformResult> {
  const resp = await fetch(`${BASE}/api/v1/audio/waveform?path=${encodeURIComponent(path)}&width=${width}`);
  if (!resp.ok) throw new Error(await parseError(resp));
  return resp.json();
}

export async function uploadAudio(file: File): Promise<UploadResult> {
  const form = new FormData();
  form.append("file", file, file.name);
  const resp = await fetch(`${BASE}/api/v1/audio/upload`, { method: "POST", body: form });
  if (!resp.ok) throw new Error(await parseError(resp));
  return resp.json();
}

export function streamUrl(path: string): string {
  return `${BASE}/api/v1/audio/stream?path=${encodeURIComponent(path)}`;
}

export async function backendHealth(): Promise<boolean> {
  try {
    const resp = await fetch(`${BASE}/health/`);
    if (!resp.ok) return false;
    const body = await resp.json();
    return body?.status === "ok";
  } catch {
    return false;
  }
}

export async function createTranscriptionJob(audioPath: string, name?: string) {
  const resp = await fetch(`${BASE}/api/v1/transcribe/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ audio_path: audioPath, name: name ?? null }),
  });
  if (!resp.ok) throw new Error(await parseError(resp));
  return resp.json() as Promise<{ job_id: string; status: string; created_at: string | null }>;
}

export async function fetchTranscriptionJob(jobId: string) {
  const resp = await fetch(`${BASE}/api/v1/transcribe/${encodeURIComponent(jobId)}`);
  if (!resp.ok) throw new Error(await parseError(resp));
  return resp.json();
}

export async function fetchTranscript(jobId: string) {
  const resp = await fetch(`${BASE}/api/v1/transcribe/${encodeURIComponent(jobId)}/transcript`);
  if (!resp.ok) {
    const msg = await parseError(resp);
    // 409 means job not ready — surface it as a typed error
    if (resp.status === 409) {
      const err = new Error(msg) as Error & { code: string };
      err.code = "not_ready";
      throw err;
    }
    throw new Error(msg);
  }
  return resp.json();
}

export async function fetchModelStatus() {
  const resp = await fetch(`${BASE}/api/v1/models/status`);
  if (!resp.ok) return null;
  return resp.json() as Promise<{ model: string; installed: boolean; path: string | null; message: string }>;
}
