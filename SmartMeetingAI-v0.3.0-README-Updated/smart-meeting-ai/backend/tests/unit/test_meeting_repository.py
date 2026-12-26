from io import BytesIO
from threading import RLock

import pytest
from fastapi import UploadFile

from src.config.settings import get_settings
from src.services.meeting_service import MeetingService


@pytest.mark.asyncio
async def test_meeting_persistence_and_file_lifecycle(tmp_path):
    service = MeetingService()
    service.upload_path = tmp_path / "uploads"
    service.meetings_path = tmp_path / "meetings"
    service.database_path = tmp_path / "db.sqlite3"
    service.upload_path.mkdir()
    service.meetings_path.mkdir()
    service._initialize_database()

    upload = UploadFile(filename="lecture.wav", file=BytesIO(b"fake-audio-data"), headers={"content-type": "audio/wav"})
    meeting = await service.create_meeting(upload, "fa", "هوش مصنوعی")
    meeting_id = meeting["id"]

    assert service.get_meeting(meeting_id)["status"] == "queued"
    service.update_meeting(meeting_id, status="completed", progress=100)
    assert service.get_meetings()[0]["progress"] == 100
    removed = service.delete_meeting(meeting_id)
    assert removed["id"] == meeting_id
    assert service.get_meetings() == []


def test_recover_interrupted_jobs_marks_pending_meetings_failed(tmp_path):
    service = MeetingService.__new__(MeetingService)
    service.settings = get_settings()
    service.upload_path = tmp_path
    service.meetings_path = tmp_path
    service.database_path = tmp_path / "recovery.sqlite3"
    service._lock = RLock()
    service._initialize_database()
    meeting = {
        "id": "00000000-0000-4000-8000-000000000001",
        "title": "Interrupted",
        "original_filename": "sample.wav",
        "file_size": 10,
        "language": "fa",
        "status": "processing",
        "progress": 42,
        "created_at": "2026-01-01T00:00:00+00:00",
        "transcript": None,
        "error": None,
    }
    service._write_metadata(meeting)

    recovered = service.recover_interrupted_jobs()
    result = service.get_meeting(meeting["id"])

    assert recovered == 1
    assert result["status"] == "failed"
    assert "راه‌اندازی مجدد" in result["error"]
