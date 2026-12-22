import { formatTime } from "../utils/formatTime";

interface Props {
  playing: boolean;
  currentTime: number;
  duration: number;
  onToggle: () => void;
  disabled: boolean;
}

export function PlayerControls({ playing, currentTime, duration, onToggle, disabled }: Props) {
  return (
    <div className="controls">
      <button
        type="button"
        className="play-btn"
        onClick={onToggle}
        disabled={disabled}
        aria-label={playing ? "Pause" : "Play"}
      >
        {playing ? "❚❚" : "▶"}
      </button>
      <span className="time" aria-live="off">
        {formatTime(currentTime)} <span className="sep">/</span> {formatTime(duration)}
      </span>
    </div>
  );
}
