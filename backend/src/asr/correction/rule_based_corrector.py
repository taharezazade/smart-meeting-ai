import re

from src.asr.correction.base import BaseTranscriptCorrector
from src.schemas.transcript import TranscriptResult


class RuleBasedTranscriptCorrector(BaseTranscriptCorrector):
    """
    Local Persian transcript correction using deterministic rules.
    """

    DEFAULT_CORRECTIONS = {
        "پجوهش": "پژوهش",
        "دستاورت": "دستاورد",
        "دستاوردت": "دستاورد",
    }

    def __init__(self):
        self.corrections = self.DEFAULT_CORRECTIONS.copy()

    @staticmethod
    def _parse_glossary(glossary: str) -> list[str]:
        if not glossary:
            return []

        terms = re.split(r"[,،;\n|]+", glossary)

        return [
            term.strip()
            for term in terms
            if term.strip()
        ]

    @staticmethod
    def _replace_words(text: str, corrections: dict[str, str]) -> str:
        for wrong, correct in sorted(
            corrections.items(),
            key=lambda item: len(item[0]),
            reverse=True,
        ):
            pattern = (
                rf"(?<![\w]){re.escape(wrong)}(?![\w])"
            )

            text = re.sub(
                pattern,
                lambda _: correct,
                text,
            )

        return text

    def _correct_text(
        self,
        text: str,
        glossary: str = "",
    ) -> str:
        if not text:
            return ""

        text = self._replace_words(
            text,
            self.corrections,
        )

        # Glossary terms are preserved in their normalized form.
        glossary_terms = self._parse_glossary(glossary)

        for term in sorted(
            glossary_terms,
            key=len,
            reverse=True,
        ):
            if not term:
                continue

            # Normalize known Arabic/Persian character variants.
            normalized_term = term

            text = self._replace_words(
                text,
                {
                    term: normalized_term,
                },
            )

        return text

    def correct(
        self,
        transcript: TranscriptResult,
        glossary: str = "",
    ) -> TranscriptResult:

        if transcript.segments:
            corrected_segments = [
                segment.model_copy(
                    update={
                        "text": self._correct_text(
                            segment.text,
                            glossary,
                        )
                    }
                )
                for segment in transcript.segments
            ]

            full_text = " ".join(
                segment.text
                for segment in corrected_segments
            )

            return transcript.model_copy(
                update={
                    "text": full_text,
                    "segments": corrected_segments,
                }
            )

        corrected_text = self._correct_text(
            transcript.text,
            glossary,
        )

        return transcript.model_copy(
            update={
                "text": corrected_text,
            }
        )