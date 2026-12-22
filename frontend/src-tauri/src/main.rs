// ShreeOOS — Tauri desktop shell.
//
// THIS FILE IS A SCAFFOLD.
// It has not been compiled in the environment where it was written
// (no Rust toolchain there). It must be built on Windows before use:
//   npm run tauri dev            (dev)
//   npm run tauri build           (production MSI/NSIS installer)

fn main() {
    // Open a system window around the frontend.
    //
    // The FastAPI backend is expected to run as a separate local process on
    // 127.0.0.1:8765. In dev, start it with:
    //   cd backend && uvicorn main:app --host 127.0.0.1 --port 8765
    // Production builds (Windows) will spawn the bundled backend here —
    // that is the first Milestone-5 task and is intentionally NOT wired up yet.
    // The frontend talks to it over HTTP over 127.0.0.1; it never leaves the machine.
    #[cfg(not(debug_assertions))]
    let args = std::env::args().collect::<Vec<_>>();

    tauri::Builder::default()
        .setup(|_app| {
            // Honest stub: report that the backend is a separate process.
            // (Window is still opened fine in dev; backend state will be shown
            // by the frontend's backend-status indicator.)
            Ok(())
        })
        .run(tauri::generate_context!())
        .expect("error while running ShreeOOS");
}
