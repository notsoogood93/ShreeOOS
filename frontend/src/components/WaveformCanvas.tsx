import { useEffect, useRef, useCallback } from "react";
import type { WaveformResult } from "../types/audio";

interface Props {
  waveform: WaveformResult | null;
  currentTime: number;
  duration: number;
  onSeek: (time: number) => void;
}

export function WaveformCanvas({ waveform, currentTime, duration, onSeek }: Props) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const currentTimeRef = useRef(currentTime);
  const durationRef = useRef(duration);
  const waveformRef = useRef(waveform);
  currentTimeRef.current = currentTime;
  durationRef.current = duration;
  waveformRef.current = waveform;

  const draw = useCallback(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const wf = waveformRef.current;
    const dpr = window.devicePixelRatio || 1;
    const cssWidth = canvas.clientWidth;
    const cssHeight = canvas.clientHeight;
    if (!cssWidth || !cssHeight) return;
    if (canvas.width !== cssWidth * dpr || canvas.height !== cssHeight * dpr) {
      canvas.width = cssWidth * dpr;
      canvas.height = cssHeight * dpr;
    }
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, cssWidth, cssHeight);

    ctx.fillStyle = "#15171c";
    ctx.fillRect(0, 0, cssWidth, cssHeight);

    if (!wf || wf.peaks.length === 0) {
      ctx.fillStyle = "#4b5563";
      ctx.font = "12px system-ui";
      ctx.textAlign = "center";
      ctx.fillText("Open an audio file to see the waveform", cssWidth / 2, cssHeight / 2);
      return;
    }

    const bars = wf.peaks.length;
    const gap = cssWidth / bars;
    const barWidth = Math.max(1, gap - 1);
    const center = cssHeight / 2;

    // bars
    for (let i = 0; i < bars; i++) {
      const peak = wf.peaks[i];
      const normalized = Math.max(0.02, Math.min(1, peak));
      const barHeight = normalized * (cssHeight * 0.8);
      const x = i * gap;
      const isPlayed = durationRef.current > 0 && (i / bars) * durationRef.current <= currentTimeRef.current;
      ctx.fillStyle = isPlayed ? "#38b6ff" : "#3d4656";
      ctx.fillRect(x, center - barHeight / 2, barWidth, barHeight);
    }

    // playhead
    const dur = durationRef.current || wf.duration_seconds;
    if (dur > 0) {
      const frac = currentTimeRef.current / dur;
      const px = frac * cssWidth;
      ctx.fillStyle = "#ffd166";
      ctx.fillRect(px - 1, 0, 2, cssHeight);
    }
  }, []);

  useEffect(() => {
    draw();
    // continuous redraw is too costly; the canvas updates on state changes
    return () => {};
  }, [waveform, currentTime, duration, draw]);

  const handleClick = useCallback(
    (e: React.MouseEvent<HTMLCanvasElement>) => {
      const wf = waveformRef.current;
      if (!wf) return;
      const canvas = canvasRef.current;
      if (!canvas) return;
      const rect = canvas.getBoundingClientRect();
      const frac = (e.clientX - rect.left) / rect.width;
      const dur = durationRef.current || wf.duration_seconds;
      onSeek(Math.max(0, Math.min(1, frac)) * dur);
    },
    [onSeek]
  );

  return (
    <canvas
      ref={canvasRef}
      className="waveform"
      onClick={handleClick}
      aria-label="Waveform. Click to seek."
      role="slider"
      aria-valuemin={0}
      aria-valuemax={Math.round(duration)}
      aria-valuenow={Math.round(currentTime)}
      tabIndex={0}
      onKeyDown={(e) => {
        if (e.key === "ArrowLeft") onSeek(Math.max(0, currentTime - 5));
        if (e.key === "ArrowRight") onSeek(Math.min(duration, currentTime + 5));
      }}
    />
  );
}
