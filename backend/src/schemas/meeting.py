from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from src.schemas.transcript import TranscriptResult


MeetingStatus = Literal[
    "uploaded",
    "queued",
    "processing",
    "completed",
    "failed",
]


class MeetingSummary(BaseModel):
    id: str
    title: str

    original_filename: str
    file_size: int

    language: str
    status: MeetingStatus

    progress: int = 0

    created_at: datetime


class MeetingDetail(MeetingSummary):
    content_type: str | None = None

    glossary: str = ""

    transcript: TranscriptResult | None = None

    error: str | None = None

    completed_at: datetime | None = None


class MeetingUploadResponse(BaseModel):
    message: str
    meeting: MeetingDetail


class MeetingStatusResponse(BaseModel):
    meeting_id: str

    status: MeetingStatus
    progress: int

    message: str

    error: str | None = None