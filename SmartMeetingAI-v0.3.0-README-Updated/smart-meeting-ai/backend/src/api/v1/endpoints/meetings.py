from fastapi import APIRouter, BackgroundTasks, File, Form, HTTPException, Response, UploadFile
from pydantic import BaseModel, Field

from src.pipeline.meeting_pipeline import meeting_pipeline
from src.intelligence.local_analyzer import analyze_transcript
from src.exporters.meeting_exporter import export_meeting
from src.schemas.meeting import MeetingDetail, MeetingStatusResponse, MeetingSummary, MeetingUploadResponse
from src.services.meeting_service import meeting_service

router = APIRouter(prefix="/meetings", tags=["Meetings"])


class RenameMeetingRequest(BaseModel):
    title: str = Field(min_length=1, max_length=150)


class TranscriptUpdateRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2_000_000)


@router.post("/analyze", response_model=MeetingUploadResponse, status_code=202)
async def upload_meeting(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    language: str = Form("auto"),
    glossary: str = Form(""),
):
    if language not in {"auto", "fa", "en", "mixed"}:
        raise HTTPException(status_code=422, detail="زبان انتخاب‌شده معتبر نیست.")
    meeting = await meeting_service.create_meeting(file=file, language=language, glossary=glossary)
    background_tasks.add_task(meeting_pipeline.run, meeting["id"])
    return {"message": "فایل دریافت شد و پردازش در پس‌زمینه آغاز می‌شود.", "meeting": meeting}


@router.get("", response_model=list[MeetingSummary])
async def get_meetings():
    return meeting_service.get_meetings()


@router.get("/{meeting_id}", response_model=MeetingDetail)
async def get_meeting(meeting_id: str):
    return meeting_service.get_meeting(meeting_id)


@router.get("/{meeting_id}/status", response_model=MeetingStatusResponse)
async def get_meeting_status(meeting_id: str):
    meeting = meeting_service.get_meeting(meeting_id)
    messages = {
        "queued": "جلسه در صف پردازش قرار دارد.",
        "processing": "فایل صوتی در حال پردازش است.",
        "completed": "پردازش جلسه با موفقیت انجام شد.",
        "failed": "پردازش جلسه با خطا مواجه شد.",
        "uploaded": "فایل دریافت شده است.",
    }
    return {
        "meeting_id": meeting["id"],
        "status": meeting["status"],
        "progress": meeting["progress"],
        "message": messages.get(meeting["status"], "وضعیت نامشخص است."),
        "error": meeting.get("error"),
    }


@router.patch("/{meeting_id}/title", response_model=MeetingDetail)
async def rename_meeting(meeting_id: str, payload: RenameMeetingRequest):
    title = payload.title.strip()
    if not title:
        raise HTTPException(status_code=422, detail="عنوان نمی‌تواند خالی باشد.")
    return meeting_service.update_meeting(meeting_id, title=title)


@router.patch("/{meeting_id}/transcript", response_model=MeetingDetail)
async def update_transcript(meeting_id: str, payload: TranscriptUpdateRequest):
    meeting = meeting_service.get_meeting(meeting_id)
    if not meeting.get("transcript"):
        raise HTTPException(status_code=409, detail="متنی برای ویرایش وجود ندارد.")
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="متن نمی‌تواند خالی باشد.")
    transcript = dict(meeting["transcript"])
    transcript["text"] = text
    transcript["segments"] = []
    return meeting_service.update_meeting(
        meeting_id, transcript=transcript, summary=None, key_topics=[],
        decisions=[], action_items=[], keywords=[]
    )


@router.delete("/{meeting_id}", status_code=204)
async def delete_meeting(meeting_id: str):
    meeting = meeting_service.delete_meeting(meeting_id)
    from pathlib import Path
    source = meeting_service.upload_path / f"{meeting['id']}{Path(meeting['original_filename']).suffix.lower()}"
    source.unlink(missing_ok=True)
    return Response(status_code=204)


@router.post("/{meeting_id}/intelligence", response_model=MeetingDetail)
async def analyze_meeting_intelligence(meeting_id: str):
    meeting = meeting_service.get_meeting(meeting_id)
    transcript = meeting.get("transcript") or {}
    if not transcript.get("text", "").strip():
        raise HTTPException(status_code=409, detail="ابتدا باید تبدیل گفتار به متن تکمیل شود.")
    analysis = analyze_transcript(transcript["text"])
    return meeting_service.update_meeting(meeting_id, **analysis)


@router.get("/{meeting_id}/export/{file_format}")
async def export_meeting_file(meeting_id: str, file_format: str):
    meeting = meeting_service.get_meeting(meeting_id)
    try:
        content, media_type, extension = export_meeting(meeting, file_format.lower())
    except ValueError as exc:
        raise HTTPException(status_code=415, detail=str(exc)) from exc
    filename = f"meeting-{meeting_id}.{extension}"
    return Response(content=content, media_type=media_type, headers={"Content-Disposition": f"attachment; filename=\"{filename}\"; filename*=UTF-8''{filename}"})


@router.post("/{meeting_id}/reprocess", response_model=MeetingUploadResponse, status_code=202)
async def reprocess_meeting(meeting_id: str, background_tasks: BackgroundTasks):
    meeting = meeting_service.get_meeting(meeting_id)
    if meeting["status"] in {"queued", "processing"}:
        raise HTTPException(status_code=409, detail="این جلسه در حال پردازش است.")
    try:
        meeting_service.get_source_path(meeting)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=410, detail=str(exc)) from exc
    updated = meeting_service.update_meeting(
        meeting_id,
        status="queued",
        progress=0,
        transcript=None,
        summary=None,
        key_topics=[],
        decisions=[],
        action_items=[],
        keywords=[],
        error=None,
        completed_at=None,
    )
    background_tasks.add_task(meeting_pipeline.run, meeting_id)
    return {"message": "پردازش مجدد در صف قرار گرفت.", "meeting": updated}
