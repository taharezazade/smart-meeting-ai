# Smart Meeting AI — Development Checkpoint

Date: 2026-12-26  
Version: 0.3.0

## Changes in this update

- Startup recovery marks interrupted `queued`/`processing` meetings as failed and retryable.
- Added `backend/scripts/evaluate_asr.py` for real Faster-Whisper evaluation (Persian-normalized WER/CER, RTF, duration, model settings and JSON report).
- Added unit coverage for ASR scoring/normalization and restart recovery.
- Added Settings page: persistent API base URL and `/health` connection check.
- Added Tauri 2 Windows desktop shell and PyInstaller sidecar scaffolding.
- Added Capacitor Android configuration and a client/server architecture guide.
- Updated backend version to 0.3.0 and frontend version to 1.2.0.

## Verification in the build environment

- `python -m pytest -q`: **16 passed** (Python 3.13.5 environment; project installation target remains Python 3.11–3.12).
- `python -m compileall -q src scripts desktop_entry.py`: passed.
- Frontend JS/JSX TypeScript transpilation syntax pass: passed.
- `npm ci --no-audit --no-fund`: timed out; Vite and ESLint unavailable, so production build and lint remain unverified.
- Real Faster-Whisper model inference: not run; model weights/CUDA runtime/audio reference corpus unavailable.
- Tauri Windows installer: not built; Windows/MSVC/Rust packaging environment unavailable.
- Android APK: not built; Android SDK/Gradle and physical device unavailable.

## Known architecture constraints

- Processing still uses FastAPI in-process `BackgroundTasks`. Restart recovery surfaces interrupted jobs but does not automatically resume them; a durable worker queue remains a production requirement.
- Android is currently a Capacitor client that sends recordings to a LAN/HTTPS backend. It does not perform offline Whisper inference on the phone.
- Windows desktop uses a PyInstaller sidecar. FFmpeg and model provisioning must be validated on a clean Windows machine.
- Authentication is not implemented. Do not expose the API publicly without an authentication/authorization layer and TLS.

## Next validation sequence

1. On Windows/Python 3.11 or 3.12, install backend requirements and run `pytest -q`.
2. Add human-verified Persian/mixed-language reference recordings and run `scripts/evaluate_asr.py`.
3. Install frontend dependencies, run `npm run lint` and `npm run build`.
4. Build and install the Tauri Windows installer; verify sidecar, FFmpeg, model download and data persistence.
5. Generate the Android project with Capacitor, build APK in Android Studio and test using a phone's LAN API URL.
