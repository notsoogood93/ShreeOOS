import { useEffect, useRef, useState, useCallback } from "react";

/**
 * Owns the <audio> element and exposes play/pause/seek.
 * The audio element is created lazily when a stream URL is set.
 */
export function useAudioPlayer(streamSrc: string | null) {
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const [playing, setPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);

  useEffect(() => {
    const el = audioRef.current;
    if (!el || !streamSrc) return;
    el.src = streamSrc;
    el.load();
    setCurrentTime(0);
    setDuration(0);

    const onTime = () => setCurrentTime(el.currentTime);
    const onDuration = () => setDuration(el.duration || 0);
    const onPlay = () => setPlaying(true);
    const onPause = () => setPlaying(false);
    const onEnded = () => setPlaying(false);
    el.addEventListener("timeupdate", onTime);
    el.addEventListener("durationchange", onDuration);
    el.addEventListener("play", onPlay);
    el.addEventListener("pause", onPause);
    el.addEventListener("ended", onEnded);
    // `timeupdate` fires only ~4 times/second, which skips short words
    // entirely. While playing, track the element with rAF so karaoke
    // highlighting switches on the exact word being pronounced.
    let raf = 0;
    const pump = () => {
      if (!el.paused && !el.ended) {
        setCurrentTime(el.currentTime);
        raf = window.requestAnimationFrame(pump);
      }
    };
    const onPlayPump = () => {
      cancelAnimationFrame(raf);
      raf = window.requestAnimationFrame(pump);
    };
    el.addEventListener("play", onPlayPump);
    return () => {
      cancelAnimationFrame(raf);
      el.removeEventListener("timeupdate", onTime);
      el.removeEventListener("durationchange", onDuration);
      el.removeEventListener("play", onPlay);
      el.removeEventListener("play", onPlayPump);
      el.removeEventListener("pause", onPause);
      el.removeEventListener("ended", onEnded);
    };
  }, [streamSrc]);

  const toggle = useCallback(() => {
    const el = audioRef.current;
    if (!el) return;
    if (el.paused) {
      void el.play();
    } else {
      el.pause();
    }
  }, []);

  const play = useCallback(() => {
    const el = audioRef.current;
    if (el && el.paused) void el.play();
  }, []);

  const pause = useCallback(() => {
    const el = audioRef.current;
    if (el && !el.paused) el.pause();
  }, []);

  const seekTo = useCallback((time: number) => {
    const el = audioRef.current;
    if (!el || !Number.isFinite(time)) return;
    el.currentTime = time;
    setCurrentTime(time);
  }, []);

  return { audioRef, playing, currentTime, duration, toggle, play, pause, seekTo };
}
