# Smart Meeting AI

**Version:** `0.3.0`  
**Purpose:** Persian-first, local-first audio transcription and meeting intelligence.

Smart Meeting AI accepts meeting, lecture, seminar, podcast and voice-recording files. Its current architecture combines a React/Vite client with a FastAPI service, Faster-Whisper speech recognition, local SQLite persistence and extractive meeting analysis.

## Features in this release

- Audio/video upload with extension and size validation.
- Background processing with meeting status tracking and restart recovery support.
- FFmpeg-based conversion to mono, 16 kHz WAV, with optional loudness normalization.
- Lazy-loaded Faster-Whisper ASR integration; model weights are downloaded separately on first use.
- Persian text normalization and deterministic correction rules.
- Local SQLite storage for meeting metadata and processing results.
- Offline, extractive summary, topic, decision and action-phrase extraction. This module does not claim generative understanding and does not invent missing facts.
- Transcript editing, meeting rename and deletion endpoints.
- TXT, JSON, SRT, VTT and DOCX exports. PDF export is available with a configured Persian-capable font and the required text-shaping dependencies.
- ASR evaluation utility reporting WER, CER and real-time factor.
- Desktop packaging scaffold based on Tauri 2 and a PyInstaller backend sidecar.
- Android client scaffold based on Capacitor.

## Repository layout

```text
smart-meeting-ai/
├── backend/       # FastAPI, ASR, audio pipeline, persistence, tests
├── frontend/      # React, Vite, Tailwind CSS and daisyUI
├── mobile/        # Android build notes
├── docs/          # Architecture, evaluation and implementation notes
└── README.md
```

## Requirements

- Windows 10/11 (commands below use PowerShell).
- Python 3.11 or 3.12.
- Node.js 22 LTS and npm.
- FFmpeg installed and available on `PATH`.
- Git (recommended).

For desktop packaging, install the Rust toolchain and Tauri's Windows prerequisites (including Microsoft C++ Build Tools and WebView2). For Android packaging, install Android Studio, a compatible JDK, Android SDK Platform/Build Tools and configure the SDK environment variables.

## Backend setup

From the repository root:

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn src.api.main:app --reload
```

API base URL: `http://127.0.0.1:8000`  
Interactive API reference: `http://127.0.0.1:8000/docs`  
Health endpoint: `http://127.0.0.1:8000/health`

Edit `backend/.env` to configure the service. Important ASR options include `WHISPER_MODEL`, `WHISPER_DEVICE`, `WHISPER_COMPUTE_TYPE`, `ASR_LANGUAGE`, `ASR_BEAM_SIZE` and `ASR_VAD_FILTER`. The selected model is fetched on first use and is not bundled in this repository. Choose model and compute settings according to available RAM/VRAM; `large-v3` can be resource-intensive.

## Frontend setup

Open a second terminal from the repository root:

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

The Vite development server normally runs at `http://localhost:5173`. Set `VITE_API_BASE_URL` in `frontend/.env` if the API is hosted elsewhere. The configured API origin must also be allowed by the backend CORS settings.

Production frontend checks:

```powershell
npm run lint
npm run build
```

## Tests and ASR evaluation

Backend automated tests:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -q
```

A successful unit-test run does **not** prove that real speech recognition works on a particular machine. To evaluate real Whisper inference, prepare an audio file and a UTF-8 reference transcript, then run:

```powershell
python scripts/evaluate_asr.py --audio "path/to/audio.wav" --reference "path/to/reference.txt" --language fa
```

The evaluation output includes WER/CER and real-time-factor metrics. Use representative Persian recordings and manually review the transcript; recognition quality varies with recording quality, speakers, vocabulary and hardware. See [`docs/ASR-EVALUATION.md`](docs/ASR-EVALUATION.md).

## Data and privacy

By default, the backend stores the SQLite database at `backend/storage/smart_meeting.db` and uploaded audio under `backend/storage/uploads`. Keep the database and uploads directory together when backing up or migrating data. These files may contain private meeting content; protect them accordingly. Do not commit `.env`, API keys, recordings, transcripts or the local database.

## Desktop application (Windows)

The repository includes Tauri 2 configuration and a PyInstaller sidecar build script. These are build scaffolds, not a prebuilt installer. Follow [`docs/DESKTOP-ARCHITECTURE.md`](docs/DESKTOP-ARCHITECTURE.md) to prepare the backend binary, configure Tauri resources and build the Windows installer on a Windows machine with the required toolchain.

## Android application

The Capacitor configuration lives in `frontend/`; Android is a client for a separately running FastAPI backend. Configure the API endpoint for the target device/network, then generate or synchronize the native Android project and build it with Android Studio/Gradle. The current design does not provide on-device offline ASR. Follow [`docs/ANDROID-ARCHITECTURE.md`](docs/ANDROID-ARCHITECTURE.md).

## Current limitations

- Real Whisper inference and recognition quality have not been validated as part of this source archive's automated checks.
- The processing worker uses FastAPI background tasks and is intended for a single-user local deployment, not a distributed multi-worker production service.
- Speaker diarization is not implemented.
- Meeting intelligence is currently offline, extractive and rule-based; cloud LLM providers are not automatically invoked.
- PDF output depends on a valid Persian-capable TTF font and runtime text-shaping support; validate it on the target machine.
- Android currently depends on a reachable backend; offline on-device transcription is not implemented.
- Windows installer and Android APK still need to be built and tested using their native toolchains.

## Documentation

- [Architecture](docs/architecture.md)
- [API reference](docs/api-reference.md)
- [Pipeline flow](docs/pipeline-flow.md)
- [Implementation status](docs/IMPLEMENTATION_STATUS.md)
- [Development roadmap](docs/development-roadmap.md)
- [Development checkpoint](docs/DEVELOPMENT-CHECKPOINT.md)
- [Desktop architecture](docs/DESKTOP-ARCHITECTURE.md)
- [Android architecture](docs/ANDROID-ARCHITECTURE.md)
- [ASR evaluation](docs/ASR-EVALUATION.md)

## Versioning

The repository release version is `0.3.0`. The frontend package has its own package version (`1.2.0`); it is an independently maintained npm package version and does not replace the application release version.
