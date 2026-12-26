from abc import ABC, abstractmethod
from pathlib import Path

from src.schemas.transcript import TranscriptResult


class BaseASREngine(ABC):
    """
    Abstract base class for speech recognition engines.
    """

    @abstractmethod
    def transcribe(
        self,
        audio_path: Path,
        language: str = "auto",
        glossary: str = "",
    ) -> TranscriptResult:
        """
        Convert audio into text.

        Args:
            audio_path: Path to the processed audio file.
            language: Requested language (fa, en, auto, mixed).
            glossary: Domain-specific vocabulary.

        Returns:
            TranscriptResult
        """
        raise NotImplementedError