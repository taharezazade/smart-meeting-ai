from fastapi import APIRouter, File, Form, UploadFile

from src.schemas.meeting import (
    MeetingDetail,
    MeetingStatusResponse,
    MeetingSummary,
    MeetingUploadResponse,
)

from src.services.meeting_service import meeting_service


router = APIRouter(
    prefix="/meetings",
    tags=["Meetings"],
)


@router.post(
    "/analyze",
    response_model=MeetingUploadResponse,
)
async def upload_meeting(
    file: UploadFile = File(...),
    language: str = Form("auto"),
    glossary: str = Form(""),
):

    if language not in {"auto", "fa", "en", "mixed"}:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=422,
            detail="زبان انتخاب‌شده معتبر نیست.",
        )

    meeting = await meeting_service.create_meeting(
        file=file,
        language=language,
        glossary=glossary,
    )

    return {
        "message": "فایل با موفقیت دریافت شد.",
        "meeting": meeting,
    }


@router.get(
    "",
    response_model=list[MeetingSummary],
)
async def get_meetings():

    return meeting_service.get_meetings()


@router.get(
    "/{meeting_id}",
    response_model=MeetingDetail,
)
async def get_meeting(meeting_id: str):

    return meeting_service.get_meeting(meeting_id)


@router.get(
    "/{meeting_id}/status",
    response_model=MeetingStatusResponse,
)
async def get_meeting_status(meeting_id: str):

    meeting = meeting_service.get_meeting(meeting_id)

    return {
        "meeting_id": meeting["id"],
        "status": meeting["status"],
        "progress": meeting["progress"],
        "message": "فایل دریافت شده و منتظر اتصال موتور تحلیل است.",
    }