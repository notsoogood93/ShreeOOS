import { useRef } from "react";

interface Props {
  onPick: () => void;
  onUploadNative: (file: File) => void;
  loading: boolean;
  mode: "browser" | "tauri";
}

/**
 * Browser mode: <input type=file> (uploads via the backend).
 * Tauri mode: native dialog via the Tauri dialog plugin (added when the
 * Tauri shell is wired up; the Tauri build passes the chosen path through onOpenPath).
 */
export function OpenFile({ onPick, onUploadNative, loading, mode }: Props) {
  const inputRef = useRef<HTMLInputElement>(null);

  if (mode === "tauri") {
    return (
      <button type="button" className="open-btn" onClick={onPick} disabled={loading}>
        {loading ? "Loading…" : "Open audio…"}
      </button>
    );
  }

  return (
    <>
      <button type="button" className="open-btn" onClick={() => inputRef.current?.click()} disabled={loading}>
        {loading ? "Loading…" : "Open audio…"}
      </button>
      <input
        ref={inputRef}
        type="file"
        accept=".wav,.mp3,.flac,.m4a,.ogg,.opus,.aac,.wma"
        hidden
        onChange={(e) => {
          const file = e.target.files?.[0];
          if (file) onUploadNative(file);
          e.target.value = "";
        }}
      />
    </>
  );
}
