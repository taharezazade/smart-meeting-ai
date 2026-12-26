# Windows desktop architecture — v0.3.0

The desktop shell is Tauri 2. React/Vite provides the UI; a bundled Python/FastAPI sidecar runs the existing audio pipeline. SQLite and uploaded media are stored under the operating-system application data directory via `STORAGE_PATH`. The sidecar listens only on `127.0.0.1:8000`.

## Build on Windows

Prerequisites: Python 3.11 or 3.12, Node.js 22 LTS, Rust stable with the MSVC target, Visual Studio Build Tools (C++ workload), WebView2 Runtime, and FFmpeg available in `PATH`.

```powershell
# Backend runtime + one-file sidecar
cd backend
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
 pip install pyinstaller
.\scripts\build_desktop_backend.ps1

# Tauri shell
cd ..\frontend
npm ci
npm install -D @tauri-apps/cli
npm install @tauri-apps/api
npx tauri build
```

The sidecar build script writes `frontend/src-tauri/binaries/smart-meeting-backend-x86_64-pc-windows-msvc.exe`. Tauri bundles it as an external binary. Keep FFmpeg installed on the target Windows machine for this development build; bundling and licensing/notice handling for FFmpeg must be completed before a redistributable public installer.

Whisper model weights are not embedded in the installer. On first run, Faster-Whisper downloads the configured model; for offline deployment, provision model files separately and configure `WHISPER_MODEL` to their local path. GPU inference requires a compatible CTranslate2/CUDA runtime on the target machine; CPU `int8` is the fallback.

## Release gate

A successful `tauri build` is not sufficient. Test the installer on a clean Windows account, first launch/model download, no-network launch with a provisioned model, FFmpeg discovery, data persistence after upgrade, uninstall behavior, and antivirus/SmartScreen behavior. The installer is not declared production-ready until these pass.
