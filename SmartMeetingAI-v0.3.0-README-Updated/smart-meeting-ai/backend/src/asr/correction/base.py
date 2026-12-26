from abc import ABC, abstractmethod

from src.schemas.transcript import TranscriptResult


class BaseTranscriptCorrector(ABC):
    """Base interface for transcript correction engines."""

    @abstractmethod
    def correct(
        self,
        transcript: TranscriptResult,
        glossary: str = "",
    ) -> TranscriptResult:
        """Correct transcript while preserving its structure."""
        raise NotImplementedError