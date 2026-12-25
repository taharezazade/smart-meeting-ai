import shutil
import subprocess
from io import BytesIO
from pathlib import Path

import pytest
from fastapi import UploadFile

from src.asr.factory import ASRFactory
from src.config.settings import get_settings
from src.pipeline.meeting_pipeline import meeting_pipeline
from src.schemas.transcript import TranscriptResult, TranscriptSegment
from src.services.meeting_service import meeting_service


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="FFmpeg is not installed")
@pytest.mark.asyncio
async def test_full_pipeline_with_stubbed_asr(tmp_path, monkeypatch):
    settings = get_settings()
    settings.storage_path = tmp_path
    settings.audio_normalize = True
    meeting_service.upload_path = tmp_path / "uploads"
    meeting_service.meetings_path = tmp_path / "meetings"
    meeting_service.database_path = tmp_path / "smart_meeting.db"
    meeting_service.upload_path.mkdir()
    meeting_service.meetings_path.mkdir()
    meeting_service._initialize_database()

    source = tmp_path / "fixture.wav"
    generated = subprocess.run(
        [shutil.which("ffmpeg"), "-hide_banner", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=0.4", str(source)],
        capture_output=True,
    )
    assert generated.returncode == 0

    class FakeEngine:
        def transcribe(self, audio_path: Path, language: str, glossary: str):
            assert audio_path.exists()
            return TranscriptResult(
                language="fa",
                text="پجوهش و دستاورت های نو",
                segments=[TranscriptSegment(id=0, start=0, end=0.4, text="پجوهش و دستاورت های نو")],
            )

    monkeypatch.setattr(ASRFactory, "get_engine", classmethod(lambda cls: FakeEngine()))
    upload = UploadFile(filename="fixture.wav", file=BytesIO(source.read_bytes()), headers={"content-type": "audio/wav"})
    meeting = await meeting_service.create_meeting(upload, "fa", "")

    meeting_pipeline.run(meeting["id"])
    result = meeting_service.get_meeting(meeting["id"])

    assert result["status"] == "completed"
    assert result["progress"] == 100
    assert "پژوهش" in result["transcript"]["text"]
    assert "دستاورد" in result["transcript"]["text"]
    assert result["summary"] == result["transcript"]["text"]
    assert isinstance(result["key_topics"], list)
    assert isinstance(result["decisions"], list)
    assert isinstance(result["action_items"], list)
    assert not (tmp_path / "processed" / f"{meeting['id']}.wav").exists()
