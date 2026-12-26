from __future__ import annotations

import html
import json
import os
from pathlib import Path

from src.config.settings import get_settings


def _timestamp(seconds: float, separator: str = ",") -> str:
    milliseconds = max(0, round(float(seconds) * 1000))
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    secs, millis = divmod(remainder, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02}{separator}{millis:03}"


def _docx_export(meeting: dict) -> bytes:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    document = Document()
    title = document.add_heading(meeting.get("title", "جلسه"), level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    transcript = (meeting.get("transcript") or {}).get("text", "")
    paragraph = document.add_paragraph(transcript)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for item in [title, paragraph]:
        item._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
        for run in item.runs:
            run._element.get_or_add_rPr().append(OxmlElement("w:rtl"))
            run.font.name = "Arial"
    from io import BytesIO
    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def _pdf_export(meeting: dict) -> bytes:
    from io import BytesIO
    from reportlab.lib.enums import TA_RIGHT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
    import arabic_reshaper
    from bidi.algorithm import get_display

    configured_font = get_settings().pdf_font_path
    font_path = str(configured_font) if configured_font else os.getenv("PDF_FONT_PATH")
    candidates = [font_path] if font_path else []
    candidates.extend([
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
    ])
    selected_font = next((path for path in candidates if path and Path(path).is_file()), None)
    if not selected_font:
        raise ValueError("فونت فارسی PDF پیدا نشد؛ مقدار PDF_FONT_PATH را به مسیر یک فونت TTF فارسی تنظیم کنید.")
    if "SmartMeetingPersian" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("SmartMeetingPersian", selected_font))

    buffer = BytesIO()
    document = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=42, leftMargin=42, topMargin=42, bottomMargin=42)
    style = ParagraphStyle("Persian", fontName="SmartMeetingPersian", fontSize=11, leading=20, alignment=TA_RIGHT)
    title_style = ParagraphStyle("PersianTitle", parent=style, fontSize=16, leading=25, spaceAfter=16)
    title = html.escape(meeting.get("title", "جلسه"))
    raw_text = (meeting.get("transcript") or {}).get("text", "")
    shaped_title = get_display(arabic_reshaper.reshape(title))
    shaped_text = "<br/>".join(
        get_display(arabic_reshaper.reshape(html.escape(line)))
        for line in raw_text.splitlines()
    )
    story = [Paragraph(shaped_title, title_style), Spacer(1, 8), Paragraph(shaped_text, style)]
    document.build(story)
    return buffer.getvalue()


def export_meeting(meeting: dict, file_format: str) -> tuple[bytes, str, str]:
    transcript = meeting.get("transcript") or {}
    text = transcript.get("text", "")
    segments = transcript.get("segments", [])
    title = meeting.get("title", "Meeting")
    if file_format == "txt":
        return f"{title}\n\n{text}\n".encode("utf-8-sig"), "text/plain; charset=utf-8", "txt"
    if file_format == "json":
        return json.dumps(meeting, ensure_ascii=False, indent=2).encode("utf-8"), "application/json", "json"
    if file_format in {"srt", "vtt"}:
        blocks = []
        for index, segment in enumerate(segments, start=1):
            separator = "." if file_format == "vtt" else ","
            line = f"{_timestamp(segment.get('start', 0), separator)} --> {_timestamp(segment.get('end', 0), separator)}\n{segment.get('text', '')}"
            blocks.append(f"{index}\n{line}" if file_format == "srt" else line)
        prefix = "WEBVTT\n\n" if file_format == "vtt" else ""
        media = "text/vtt; charset=utf-8" if file_format == "vtt" else "application/x-subrip; charset=utf-8"
        return (prefix + "\n\n".join(blocks) + "\n").encode("utf-8-sig"), media, file_format
    if file_format == "docx":
        return _docx_export(meeting), "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "docx"
    if file_format == "pdf":
        return _pdf_export(meeting), "application/pdf", "pdf"
    raise ValueError("فرمت خروجی پشتیبانی نمی‌شود.")
