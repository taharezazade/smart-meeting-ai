# Android architecture — v0.3.0

## Current implementation

Android is a Capacitor client. The React application is compiled into `frontend/dist` and hosted in the Android WebView. Audio files are uploaded to the FastAPI service; SQLite persistence, FFmpeg conversion, Faster-Whisper inference and transcript analysis remain on the backend host.

This is intentional for the current release: the existing Python/CTranslate2 Faster-Whisper runtime is not an Android-native inference engine and must not be presented as on-device Whisper.

## Network contract

- Configure the API base URL in **Settings**.
- For a phone on the same Wi-Fi, use the computer's LAN address, for example `http://192.168.1.20:8000`.
- Bind the backend to the LAN interface (`HOST=0.0.0.0`) only on a trusted network and allow the port through the host firewall.
- For remote access, use a secured HTTPS endpoint. Do not expose an unauthenticated development API directly to the public internet.
- `localhost` on Android means the phone itself, not the computer running the backend.

## Build

1. Install Node.js 22 LTS, Android Studio, Android SDK Platform, Platform Tools and a compatible JDK (Android Studio's bundled JBR is recommended).
2. From `frontend/`, install the Capacitor packages:

   ```powershell
   npm install @capacitor/core @capacitor/cli @capacitor/android
   npx cap add android
   npm run build
   npx cap sync android
   npx cap open android
   ```

3. In Android Studio, select a physical device or emulator and run the app. For a distributable APK, use **Build > Build Bundle(s) / APK(s) > Build APK(s)**.
4. Install the APK and set the backend LAN/HTTPS URL in Settings. Verify upload, progress polling, transcript editing, export and retry.

## Security and production requirements before public release

- Add user authentication and per-user authorization before remote deployment.
- Enforce TLS, request limits and upload quotas at the server/reverse proxy.
- Add resumable uploads for unreliable mobile networks.
- Add Android foreground-work integration for long uploads and notifications.
- Add a native local-ASR runtime only after selecting and benchmarking an Android-compatible model/runtime (e.g. ONNX Runtime or a dedicated mobile ASR model) on target devices. The current APK is a remote-processing client, not offline transcription.
