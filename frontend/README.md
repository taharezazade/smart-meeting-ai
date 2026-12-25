# Smart Meeting AI — Frontend

React single-page application built with Vite. It provides the user interface for meeting upload, processing, transcript and meeting workflows, and backend connectivity.

## Requirements

- Node.js 22 LTS (recommended).
- npm.
- The Smart Meeting AI FastAPI backend running and reachable from the browser.

## Install and run

Windows PowerShell:

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

Other shells:

```bash
cd frontend
npm ci
cp .env.example .env
npm run dev
```

Vite normally serves the application at `http://localhost:5173`.

## Environment

Set `VITE_API_BASE_URL` in `.env` to the backend origin, for example:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_NAME=Smart Meeting AI
```

Vite exposes variables prefixed with `VITE_` to browser code. Never put API secrets, private tokens or server-side credentials in frontend environment variables. If the frontend and backend use different origins, add the frontend origin to the backend's `CORS_ORIGINS` setting.

## Technology

- React 18 and React Router DOM
- Vite 5
- Tailwind CSS 4 and daisyUI 5
- Axios for HTTP communication
- react-hot-toast for notifications
- iconsax-react for iconography

## Quality checks

```powershell
npm run lint
npm run build
npm run preview
```

`npm run build` creates the production bundle in `dist/`. `npm run preview` serves that bundle locally for a production-build check.

## Android integration

Capacitor is configured in this frontend. The Android native project consumes the built web assets and communicates with the configured FastAPI backend. See [`../docs/ANDROID-ARCHITECTURE.md`](../docs/ANDROID-ARCHITECTURE.md). The Android app currently does not perform offline speech recognition on-device.

## Windows desktop integration

The Tauri 2 project is under `src-tauri/`. It wraps the web frontend and is configured to bundle a backend sidecar. See [`../docs/DESKTOP-ARCHITECTURE.md`](../docs/DESKTOP-ARCHITECTURE.md). A working native build requires the Rust/Tauri toolchain and a successfully built sidecar binary.
