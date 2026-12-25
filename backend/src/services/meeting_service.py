from __future__ import annotations

import json
import re
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock
from typing import Any

from fastapi import HTTPException, UploadFile

from src.config.settings import get_settings


class MeetingService:
    """SQLite-backed meeting repository with atomic transactional writes."""

    def __init__(self) -> None:
        self.settings = get_settings()
        self.upload_path = self.settings.uploads_path
        self.meetings_path = self.settings.meetings_path
        self.upload_path.mkdir(parents=True, exist_ok=True)
        self.meetings_path.mkdir(parents=True, exist_ok=True)
        self.database_path = self.settings.storage_path / "smart_meeting.db"
        self._lock = RLock()
        self._initialize_database()

    @contextmanager
    def _connect(self):
        connection = sqlite3.connect(self.database_path, timeout=30)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA foreign_keys=ON")
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def _initialize_database(self) -> None:
        with self._connect() as connection:
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute(
                "CREATE TABLE IF NOT EXISTS meetings ("
                "id TEXT PRIMARY KEY, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, "
                "status TEXT NOT NULL, data TEXT NOT NULL)"
            )
            connection.execute("CREATE INDEX IF NOT EXISTS idx_meetings_created_at ON meetings(created_at DESC)")
            connection.execute("CREATE INDEX IF NOT EXISTS idx_meetings_status ON meetings(status)")

    def _write_metadata(self, meeting: dict[str, Any]) -> None:
        now = datetime.now(timezone.utc).isoformat()
        payload = json.dumps(meeting, ensure_ascii=False)
        with self._lock, self._connect() as connection:
            connection.execute(
                "INSERT INTO meetings(id, created_at, updated_at, status, data) VALUES (?, ?, ?, ?, ?) "
                "ON CONFLICT(id) DO UPDATE SET updated_at=excluded.updated_at, status=excluded.status, data=excluded.data",
                (meeting["id"], meeting["created_at"], now, meeting["status"], payload),
            )

    async def create_meeting(self, file: UploadFile, language: str, glossary: str) -> dict:
        original_filename = Path(file.filename or "").name
        extension = Path(original_filename).suffix.lower()
        if extension not in self.settings.allowed_extensions:
            raise HTTPException(status_code=415, detail="فرمت فایل پشتیبانی نمی‌شود.")

        meeting_id = str(uuid.uuid4())
        file_path = self.upload_path / f"{meeting_id}{extension}"
        file_size = 0
        try:
            with file_path.open("wb") as destination:
                while chunk := await file.read(1024 * 1024):
                    file_size += len(chunk)
                    if file_size > self.settings.max_upload_size_bytes:
                        raise HTTPException(status_code=413, detail="حجم فایل از محدودیت مجاز بیشتر است.")
                    destination.write(chunk)
            if file_size == 0:
                raise HTTPException(status_code=422, detail="فایل ارسالی خالی است.")
        except Exception:
            file_path.unlink(missing_ok=True)
            raise
        finally:
            await file.close()

        title = re.sub(r"[\x00-\x1f]", "", Path(original_filename).stem).strip()[:150] or "جلسه جدید"
        meeting = {
            "id": meeting_id,
            "title": title,
            "original_filename": original_filename,
            "file_size": file_size,
            "content_type": file.content_type,
            "language": language,
            "glossary": glossary[:5000],
            "status": "queued",
            "progress": 0,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "transcript": None,
            "error": None,
            "completed_at": None,
            "summary": None,
            "decisions": [],
            "action_items": [],
        }
        try:
            self._write_metadata(meeting)
        except Exception:
            file_path.unlink(missing_ok=True)
            raise
        return meeting

    def update_meeting(self, meeting_id: str, **updates: Any) -> dict:
        with self._lock:
            meeting = self.get_meeting(meeting_id)
            meeting.update(updates)
            self._write_metadata(meeting)
            return meeting

    def get_meeting(self, meeting_id: str) -> dict:
        try:
            safe_id = str(uuid.UUID(meeting_id))
        except (ValueError, TypeError, AttributeError) as exc:
            raise HTTPException(status_code=404, detail="جلسه موردنظر پیدا نشد.") from exc
        with self._connect() as connection:
            row = connection.execute("SELECT data FROM meetings WHERE id = ?", (safe_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="جلسه موردنظر پیدا نشد.")
        try:
            return json.loads(row["data"])
        except json.JSONDecodeError as exc:
            raise HTTPException(status_code=500, detail="اطلاعات جلسه قابل خواندن نیست.") from exc

    def recover_interrupted_jobs(self) -> int:
        """Mark jobs interrupted by a process restart so users can safely retry them."""
        recovered = 0
        with self._lock, self._connect() as connection:
            rows = connection.execute(
                "SELECT id, data FROM meetings WHERE status IN (?, ?)",
                ("queued", "processing"),
            ).fetchall()
            now = datetime.now(timezone.utc).isoformat()
            for row in rows:
                meeting = json.loads(row["data"])
                meeting["status"] = "failed"
                meeting["error"] = "پردازش به‌دلیل راه‌اندازی مجدد برنامه متوقف شد؛ امکان تلاش مجدد وجود دارد."
                meeting["updated_at"] = now
                connection.execute(
                    "UPDATE meetings SET status = ?, updated_at = ?, data = ? WHERE id = ?",
                    ("failed", now, json.dumps(meeting, ensure_ascii=False), row["id"]),
                )
                recovered += 1
        return recovered

    def get_meetings(self) -> list[dict]:
        with self._connect() as connection:
            rows = connection.execute("SELECT data FROM meetings ORDER BY created_at DESC").fetchall()
        return [json.loads(row["data"]) for row in rows]

    def delete_meeting(self, meeting_id: str) -> dict:
        meeting = self.get_meeting(meeting_id)
        canonical_id = str(uuid.UUID(meeting_id))
        with self._connect() as connection:
            connection.execute("DELETE FROM meetings WHERE id = ?", (canonical_id,))
        return meeting

    def get_source_path(self, meeting: dict) -> Path:
        path = self.upload_path / f"{meeting['id']}{Path(meeting['original_filename']).suffix.lower()}"
        if not path.is_file():
            raise FileNotFoundError("فایل اصلی جلسه پیدا نشد.")
        return path


meeting_service = MeetingService()
