from src.asr.correction.persian_normalizer import (
    PersianNormalizer,
)
from src.asr.correction.rule_based_corrector import (
    RuleBasedTranscriptCorrector,
)
from src.schemas.transcript import TranscriptResult


class TranscriptCorrectionError(Exception):
    """Raised when transcript correction fails."""


class TranscriptCorrectionService:
    """
    Local Persian transcript correction pipeline.
    No external API or credentials required.
    """

    def __init__(self):
        self.normalizer = PersianNormalizer()
        self.corrector = RuleBasedTranscriptCorrector()

    def normalize(
        self,
        transcript: TranscriptResult,
    ) -> TranscriptResult:

        return self.normalizer.normalize_transcript(
            transcript
        )

    def correct(
        self,
        transcript: TranscriptResult,
        glossary: str = "",
    ) -> TranscriptResult:

        try:
            normalized = self.normalize(transcript)

            corrected = self.corrector.correct(
                transcript=normalized,
                glossary=glossary,
            )

            return self.normalize(corrected)

        except Exception as exc:
            raise TranscriptCorrectionError(
                f"اصلاح محلی متن ناموفق بود: {exc}"
            ) from exc


transcript_correction_service = TranscriptCorrectionService()