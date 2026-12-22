/** True when the app runs inside the Tauri webview (production desktop build). */
export function isTauri(): boolean {
  return typeof window !== "undefined" && "__TAURI__" in window;
}
