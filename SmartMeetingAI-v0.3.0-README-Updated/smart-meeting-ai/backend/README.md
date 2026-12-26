# Smart Meeting AI — Backend

FastAPI service for audio ingestion, conversion, speech recognition, meeting persistence, transcript operations, local meeting analysis and exports.

## Requirements

- Python 3.11 or 3.12 (the package requires `>=3.11,<3.13`).
- FFmpeg installed and available on `PATH`.
- Internet access on first use if the selected Faster-Whisper model must be downloaded.

## Windows installation and run

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn src.api.main:app --reload
```

Service: `http://127.0.0.1:8000`  
OpenAPI UI: `http://127.0.0.1:8000/docs`  
Health check: `http://127.0.0.1:8000/health`

## Configuration

All local settings are read from `.env`; use `.env.example` as the template. Common settings:

| Variable | Purpose |
|---|---|
| `HOST`, `PORT` | Bind address and port |
| `API_V1_PREFIX` | Versioned API prefix |
| `CORS_ORIGINS` | Allowed frontend origins |
| `WHISPER_MODEL` | Faster-Whisper model identifier |
| `WHISPER_DEVICE` | `auto`, `cpu` or supported CUDA device |
| `WHISPER_COMPUTE_TYPE` | Compute precision supported by the selected device |
| `ASR_LANGUAGE` | Recognition language mode |
| `ASR_BEAM_SIZE` | Beam-search width |
| `ASR_VAD_FILTER` | Voice activity detection toggle |
| `MAX_UPLOAD_SIZE_MB` | Maximum accepted upload size |
| `STORAGE_PATH` | Local data directory |
| `PDF_FONT_PATH` | Optional Persian-capable TTF font for PDF output |

Model weights are not included in the source archive. `large-v3` generally requires more memory and compute than smaller models. Confirm the installed CTranslate2/PyTorch/CUDA environment before selecting GPU execution; `auto` can be used as a starting point.

## Tests

```powershell
pytest -q
```

The test suite validates application components and API behavior. It does not replace a real inference test using an actual recording and reference transcript.

## Real ASR evaluation

From `backend/`, provide a supported audio file and a UTF-8 reference text file:

```powershell
python scripts/evaluate_asr.py --audio "path/to/audio.wav" --reference "path/to/reference.txt" --language fa
```

Review WER, CER, processing time/real-time factor and the generated transcript. See [`../docs/ASR-EVALUATION.md`](../docs/ASR-EVALUATION.md).

## Storage and backup

- SQLite database: `storage/smart_meeting.db`
- Uploaded audio: `storage/uploads/`
- Processed artifacts: `storage/processed/`

Back up the database and corresponding audio/artifact directories together. Treat recordings and transcripts as confidential data. Keep `.env` and all secrets out of version control.

## Desktop sidecar

`desktop_entry.py` is the backend entry point used by the desktop packaging workflow. See [`../docs/DESKTOP-ARCHITECTURE.md`](../docs/DESKTOP-ARCHITECTURE.md) and `scripts/build_desktop_backend.ps1`. The packaged sidecar and final Windows installer must be built and verified on the target Windows environment.
