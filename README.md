# Smart Meeting & Audio Intelligence Pipeline

A modular Persian-first audio intelligence application. It accepts meeting, lecture, seminar, podcast, and voice-note recordings; transcribes Persian, English, and code-switched speech; and extracts structured meeting minutes.

## Stack

- Backend: Python 3.11+, FastAPI, Pydantic v2, faster-whisper, FFmpeg
- Text: Persian/English normalization, optional Hazm
- Intelligence: provider-based LLM integration with structured output
- Frontend: React + Vite + Tailwind CSS v4 + daisyUI
- UI feedback: react-hot-toast
- Icons: iconsax-react
- Motion: CSS animations and transitions (kept lightweight and accessible)

## Repository layout

- `backend/`: audio processing, ASR, text normalization, LLM extraction, exporters, API and tests
- `frontend/`: React SPA, upload flow, meeting results, transcript player and exports
- `docs/`: architecture and API documentation
- `scripts/`: local environment checks

## Quick start

See `backend/README.md` and `frontend/README.md` for platform-specific setup instructions.

## Important

1. Install FFmpeg separately and ensure `ffmpeg` is available on PATH.
2. Copy `backend/.env.example` to `backend/.env` and set provider credentials.
3. Copy `frontend/.env.example` to `frontend/.env`.
4. The initial scaffold defines architecture and configuration; pipeline implementations are added phase by phase.
5. Never commit `.env`, uploaded recordings, generated transcripts, or private meeting data.
