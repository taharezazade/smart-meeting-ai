# Implemented pipeline flow

```text
React upload
  -> FastAPI extension/size validation
  -> original file saved
  -> meeting row stored in SQLite (queued)
  -> FastAPI background task
  -> FFmpeg conversion (mono, 16 kHz, PCM WAV)
  -> optional loudness normalization
  -> Faster-Whisper ASR
  -> Persian character normalization
  -> deterministic glossary/rule correction
  -> transcript + segments + final status persisted in SQLite
  -> React polls meeting status/details
  -> optional extractive intelligence
  -> TXT / JSON / SRT / VTT / DOCX / PDF export
```

## Not yet implemented

- Voice activity detection as a separate pre-segmentation stage.
- Long-recording chunk scheduler with global timestamp offsets.
- Speaker diarization.
- Hierarchical LLM analysis and schema-validated generative outputs.
- Durable job queue and recovery after process restart.
