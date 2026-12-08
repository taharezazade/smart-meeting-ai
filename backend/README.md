# Backend setup

## Requirements

- Python 3.11 (recommended) or 3.12
- FFmpeg installed and available on PATH
- Git

## Windows PowerShell

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev,vad]"
Copy-Item .env.example .env
uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

If PowerShell blocks activation, use:
```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev,vad]"
```

## Linux / macOS

```bash
cd backend
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev,vad]"
cp .env.example .env
uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

## FFmpeg

Install FFmpeg using your operating system package manager or the official FFmpeg distribution, then verify:

```bash
ffmpeg -version
```

## Notes on Whisper compute

- CPU: start with `WHISPER_DEVICE=cpu` and `WHISPER_COMPUTE_TYPE=int8`.
- NVIDIA GPU: configure a compatible CUDA/cuDNN environment before selecting `cuda`.
- `large-v3` can require substantial RAM/VRAM. For initial smoke tests, consider `medium` or `small`.
- Do not assume `auto` selects the best device on every machine; validate the selected runtime in logs.
