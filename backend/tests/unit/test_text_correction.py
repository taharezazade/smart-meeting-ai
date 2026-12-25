from src.asr.correction import transcript_correction_service
from src.schemas.transcript import TranscriptResult, TranscriptSegment


def test_persian_normalization_and_rule_correction():
    transcript = TranscriptResult(
        language="fa",
        text="ك ي پجوهش و دستاورت های نو",
        segments=[TranscriptSegment(id=0, start=0, end=2, text="ك ي پجوهش و دستاورت های نو")],
    )
    result = transcript_correction_service.correct(transcript)
    assert "ک" in result.text
    assert "ی" in result.text
    assert "پژوهش" in result.text
    assert "دستاورد" in result.text
    assert "‌های" in result.text


def test_empty_transcript_is_safe():
    transcript = TranscriptResult(language="fa", text="", segments=[])
    assert transcript_correction_service.correct(transcript).text == ""


def test_transcript_segment_rejects_reversed_timestamps():
    import pytest
    with pytest.raises(ValueError):
        TranscriptSegment(id=0, start=3.0, end=2.0, text="invalid")
