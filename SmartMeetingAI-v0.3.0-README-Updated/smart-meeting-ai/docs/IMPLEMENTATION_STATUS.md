# Implementation status — 2026-12-26 (v0.3.0)

## Implemented in this update

- Added restart recovery for meetings left in `queued` or `processing`; interrupted jobs now become retryable failures instead of remaining stuck indefinitely.
- Added a real Faster-Whisper evaluation CLI with normalized Persian WER/CER, inference time, real-time factor and JSON reports.
- Added a Settings page with persistent API base URL configuration and a backend health check. This supports Android devices connecting to a backend over LAN/HTTPS.
- Added Tauri 2 desktop shell and Windows PyInstaller sidecar build scaffolding.
- Added Capacitor Android configuration and a documented Android client/network architecture.
- Updated app/backend package versions to 0.3.0 / 1.2.0.

## Verified in this environment

- Backend unit/integration suite: see the current test run recorded in the handoff.
- Real Faster-Whisper inference: NOT run; model weights/runtime are not installed here.
- Frontend lint/build: NOT run; npm dependency installation timed out and Vite/ESLint executables are unavailable.
- Windows EXE/installer: NOT built; Windows/MSVC/Tauri toolchain is unavailable in this environment.
- Android APK: NOT built or device-tested; Android SDK/Gradle are unavailable here.

## Remaining release blockers

1. Run the real ASR evaluation corpus on the user's Windows machine and tune model/device/compute settings.
2. Complete frontend `npm ci`, lint and production build; resolve any issues found.
3. Install Capacitor Android platform, build APK in Android Studio and test on a physical phone.
4. Build the Windows PyInstaller sidecar and Tauri installer on Windows; validate FFmpeg/model provisioning and clean-machine install.
5. Add authentication before any remote/public backend deployment.
6. Add a durable worker queue (the current FastAPI `BackgroundTasks` remain process-local); restart recovery now exposes interrupted jobs but does not automatically resume them.
7. Complete PDF RTL and full export QA.
