import json
import re
import uuid

from datetime import datetime, timezone
from pathlib import Path

from fastapi import HTTPException, UploadFile

from src.config.settings import get_settings


ALLOWED_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".ogg",
    ".flac",
    ".webm",
    ".mp4",
}


class MeetingService:

    def __init__(self):
        self.settings = get_settings()

        self.storage_path = self.settings.storage_path

        self.upload_path = self.storage_path / "uploads"
        self.meetings_path = self.storage_path / "meetings"

        self.upload_path.mkdir(parents=True, exist_ok=True)
        self.meetings_path.mkdir(parents=True, exist_ok=True)

    def _metadata_path(self, meeting_id: str) -> Path:
        return self.meetings_path / f"{meeting_id}.json"

    async def create_meeting(
        self,
        file: UploadFile,
        language: str,
        glossary: str,
    ) -> dict:

        original_filename = Path(file.filename or "").name

        extension = Path(original_filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=415,
                detail="فرمت فایل پشتیبانی نمی‌شود.",
            )

        meeting_id = str(uuid.uuid4())

        file_path = self.upload_path / f"{meeting_id}{extension}"

        max_size = self.settings.max_upload_size_mb * 1024 * 1024

        file_size = 0

        try:
            with file_path.open("wb") as destination:

                while chunk := await file.read(1024 * 1024):

                    file_size += len(chunk)

                    if file_size > max_size:
                        raise HTTPException(
                            status_code=413,
                            detail="حجم فایل از محدودیت مجاز بیشتر است.",
                        )

                    destination.write(chunk)

        except Exception:
            file_path.unlink(missing_ok=True)
            raise

        finally:
            await file.close()

        title = Path(original_filename).stem

        title = re.sub(r"[\x00-\x1f]", "", title).strip()
        title = title[:150] or "جلسه جدید"

        meeting = {
            "id": meeting_id,
            "title": title,
            "original_filename": original_filename,
            "file_size": file_size,
            "content_type": file.content_type,
            "language": language,
            "glossary": glossary,
            "status": "uploaded",
            "progress": 0,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        try:
            self._metadata_path(meeting_id).write_text(
                json.dumps(meeting, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

        except Exception:
            file_path.unlink(missing_ok=True)
            raise

        return meeting

    def get_meeting(self, meeting_id: str) -> dict:

        metadata_path = self._metadata_path(meeting_id)

        if not metadata_path.exists():
            raise HTTPException(
                status_code=404,
                detail="جلسه موردنظر پیدا نشد.",
            )

        return json.loads(metadata_path.read_text(encoding="utf-8"))

    def get_meetings(self) -> list[dict]:

        meetings = []

        for metadata_path in self.meetings_path.glob("*.json"):

            try:
                meeting = json.loads(
                    metadata_path.read_text(encoding="utf-8")
                )

                meetings.append(meeting)

            except (json.JSONDecodeError, OSError):
                continue

        return sorted(
            meetings,
            key=lambda item: item["created_at"],
            reverse=True,
        )


meeting_service = MeetingService()