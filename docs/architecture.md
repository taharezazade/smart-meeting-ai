# Architecture

## Current runtime flow

1. React uploads a recording to `POST /api/v1/meetings/analyze`.
2. FastAPI validates the extension and size, writes the original file, and stores a queued meeting record in SQLite.
3. A background task invokes the audio pipeline.
4. FFmpeg converts the source to mono 16 kHz PCM WAV. Optional loudness normalization runs next.
5. The configured ASR engine transcribes the normalized audio.
6. Persian normalization and deterministic correction run on the transcript.
7. Transcript, timestamps, status, and progress are persisted in SQLite.
8. The React details page polls while processing and displays the result when complete.
9. Offline extractive intelligence and TXT/JSON/SRT/VTT export are available after transcription.

## Backend modules

- `src/api`: FastAPI routes and application setup.
- `src/audio`: conversion, normalization and validation.
- `src/asr`: ASR abstraction, Faster-Whisper and Persian correction.
- `src/pipeline`: background processing orchestration.
- `src/intelligence`: conservative offline extractive analysis.
- `src/exporters`: transcript and meeting export formats.
- `src/services`: meeting persistence and file lifecycle.
- `src/schemas`: API data contracts.

## Persistence

SQLite stores a JSON document per meeting with indexed columns for ID, creation time and status. Original media remains in the uploads directory. SQLite uses WAL mode and parameterized queries. The database and uploads directory must be backed up together.

## Current constraints

FastAPI BackgroundTasks run in-process. A process restart can interrupt an active job; a durable queue/worker is required for robust multi-job production deployments. SQLite is the local-first store. Multi-user hosting and remote job distribution are outside the current implementation.
