from src.exporters.meeting_exporter import export_meeting
from src.intelligence.local_analyzer import analyze_transcript


def test_local_analyzer_extracts_only_present_sentences():
    text = "جلسه درباره طراحی سامانه برگزار شد. تصمیم گرفتیم نسخه آزمایشی آماده شود. علی باید گزارش را ارسال کند."
    result = analyze_transcript(text)
    assert "تصمیم گرفتیم نسخه آزمایشی آماده شود." in result["decisions"]
    assert result["action_items"][0]["description"] == "علی باید گزارش را ارسال کند."
    assert result["summary"]


def test_srt_export_uses_valid_timestamp_format():
    meeting = {"title": "جلسه", "transcript": {"text": "سلام", "segments": [{"start": 1.25, "end": 2.5, "text": "سلام"}]}}
    content, media_type, extension = export_meeting(meeting, "srt")
    decoded = content.decode("utf-8-sig")
    assert "00:00:01,250 --> 00:00:02,500" in decoded
    assert media_type.startswith("application/x-subrip")
    assert extension == "srt"


def test_docx_export_creates_office_document():
    from zipfile import ZipFile
    from io import BytesIO

    meeting = {"title": "جلسه آزمایشی", "transcript": {"text": "متن فارسی جلسه", "segments": []}}
    content, media_type, extension = export_meeting(meeting, "docx")
    with ZipFile(BytesIO(content)) as archive:
        assert "word/document.xml" in archive.namelist()
    assert media_type.startswith("application/vnd.openxmlformats")
    assert extension == "docx"
