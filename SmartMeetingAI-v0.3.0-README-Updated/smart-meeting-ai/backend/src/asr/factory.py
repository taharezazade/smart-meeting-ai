from threading import Lock

from src.asr.base import BaseASREngine
from src.asr.engines.whisper_engine import FasterWhisperEngine
from src.config.settings import get_settings


class ASRFactory:

    _engine: BaseASREngine | None = None

    _lock = Lock()

    @classmethod
    def get_engine(cls) -> BaseASREngine:
        """
        Return a shared ASR engine instance.
        """

        if cls._engine is not None:
            return cls._engine

        with cls._lock:

            if cls._engine is not None:
                return cls._engine

            settings = get_settings()

            engine_name = settings.asr_engine.lower()

            if engine_name == "faster-whisper":

                cls._engine = FasterWhisperEngine()

            else:

                raise ValueError(
                    f"موتور ASR پشتیبانی نمی‌شود: {engine_name}"
                )

        return cls._engine

    @classmethod
    def reset(cls) -> None:
        """
        Reset the cached engine instance.
        """

        with cls._lock:
            cls._engine = None