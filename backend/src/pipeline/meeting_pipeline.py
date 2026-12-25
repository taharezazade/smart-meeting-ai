from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path

from src.asr.correction import transcript_correction_service
from src.asr.factory import ASRFactory
from src.audio.converter import AudioConverter
from src.audio.normalizer import AudioNormalizer
from src.config.settings import get_settings
from src.intelligence.local_analyzer import analyze_transcript
from src.services.meeting_service import meeting_service

logger = logging.getLogger(__name__)


class MeetingPipeline:
    """Synchronous processing pipeline executed by FastAPI's background worker."""

    def run(self, meeting_id: str) -> None:
        processed_path: Path | None = None
        try:
            meeting = meeting_service.get_meeting(meeting_id)
            source_path = meeting_service.get_source_path(meeting)
            meeting_service.update_meeting(meeting_id, status="processing", progress=5, error=None)
            settings = get_settings()
            converter = AudioConverter()
            processed_path = settings.processed_path / f"{meeting_id}.wav"
            converter.convert_to_wav(source_path, processed_path)
            meeting_service.update_meeting(meeting_id, progress=25)

            asr_path = processed_path
            if settings.audio_normalize:
                normalized_path = settings.processed_path / f"{meeting_id}_normalized.wav"
                AudioNormalizer().normalize(processed_path, normalized_path)
                asr_path = normalized_path
            meeting_service.update_meeting(meeting_id, progress=35)

            engine = ASRFactory.get_engine()
            transcript = engine.transcribe(
                audio_path=asr_path,
                language=meeting.get("language", "auto"),
                glossary=meeting.get("glossary", ""),
            )
            meeting_service.update_meeting(meeting_id, progress=85)
            corrected = transcript_correction_service.correct(
                transcript,
                glossary=meeting.get("glossary", ""),
            )
            meeting_service.update_meeting(meeting_id, progress=92)

            # Local extractive intelligence is automatic and requires no API key.
            # A failure here must not discard a valid transcript.
            try:
                intelligence = analyze_transcript(corrected.text)
            except Exception:
                logger.exception("Local intelligence analysis failed: %s", meeting_id)
                intelligence = {
                    "summary": None,
                    "key_topics": [],
                    "decisions": [],
                    "action_items": [],
                    "keywords": [],
                }

            meeting_service.update_meeting(
                meeting_id,
                status="completed",
                progress=100,
                transcript=corrected.model_dump(mode="json"),
                **intelligence,
                completed_at=datetime.now(timezone.utc).isoformat(),
                error=None,
            )
        except Exception as exc:
            logger.exception("Meeting processing failed: %s", meeting_id)
            try:
                meeting_service.update_meeting(
                    meeting_id,
                    status="failed",
                    error=str(exc)[:2000],
                    progress=meeting_service.get_meeting(meeting_id).get("progress", 0),
                )
            except Exception:
                logger.exception("Could not persist failure state for %s", meeting_id)
        finally:
            # Keep normalized WAV only while needed; original upload is retained for reprocessing.
            if processed_path:
                processed_path.unlink(missing_ok=True)
                settings = get_settings()
                (settings.processed_path / f"{meeting_id}_normalized.wav").unlink(missing_ok=True)


meeting_pipeline = MeetingPipeline()
