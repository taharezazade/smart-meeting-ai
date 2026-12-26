# Smart Meeting AI — Android

The Android client is based on Capacitor and uses the React application in `../frontend` as its web layer. The current architecture connects to a separately running Smart Meeting AI FastAPI backend; speech recognition is not performed locally on the Android device in this release.

## Prerequisites

- Node.js 22 LTS and npm.
- Android Studio with a compatible JDK, Android SDK Platform and Android SDK Build Tools.
- A reachable backend endpoint. For a physical device, `localhost` refers to the device itself; use the development computer's reachable LAN address or a deployed HTTPS endpoint as appropriate.

## Build workflow

Run these commands from `frontend/`:

```powershell
npm ci
Copy-Item .env.example .env
# Set VITE_API_BASE_URL to an address reachable by the Android device.
npm run build
npx cap add android
npx cap sync android
npx cap open android
```

If the native `android/` project already exists, do not run `npx cap add android` again; run `npx cap sync android` after each frontend build. Build and sign the APK/AAB through Android Studio or Gradle using the appropriate debug/release configuration.

## Network and security notes

- Configure the API URL for the actual device network; `http://localhost:8000` will not reach the host computer from a physical phone.
- Android cleartext HTTP is disabled in the current Capacitor configuration. Prefer HTTPS for deployed services. Only change cleartext/network security settings deliberately for a controlled local development setup.
- Do not embed private API keys or backend credentials in the mobile client.
- The backend must allow the app's origin/network requests and be reachable from the device.

See [`../docs/ANDROID-ARCHITECTURE.md`](../docs/ANDROID-ARCHITECTURE.md) for the architecture and remaining implementation/validation work.
