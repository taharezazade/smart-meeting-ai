from pathlib import Path
from threading import Lock

from faster_whisper import WhisperModel

from src.asr.base import BaseASREngine
from src.config.settings import get_settings
from src.schemas.transcript import (
    TranscriptResult,
    TranscriptSegment,
)


class ASRError(Exception):
    """Raised when speech recognition fails."""


class FasterWhisperEngine(BaseASREngine):

    def __init__(self):

        self.settings = get_settings()

        self._model: WhisperModel | None = None

        self._model_lock = Lock()
        self._inference_lock = Lock()

    def _load_model(self) -> WhisperModel:
        """
        Load Whisper model only when required.
        """

        if self._model is not None:
            return self._model

        with self._model_lock:

            if self._model is not None:
                return self._model

            try:

                self._model = WhisperModel(
                    model_size_or_path=self.settings.whisper_model,
                    device=self.settings.whisper_device,
                    compute_type=self.settings.whisper_compute_type,
                )

            except Exception as exc:

                raise ASRError(
                    f"بارگذاری مدل Whisper ناموفق بود: {exc}"
                ) from exc

        return self._model

    def _resolve_language(
        self,
        language: str,
    ) -> str | None:
        """
        Resolve requested language.

        None means automatic language detection.
        """

        language = (language or "auto").strip().lower()

        if language in {"auto", "mixed"}:
            return None

        if language in {"fa", "en"}:
            return language

        raise ASRError(
            f"زبان انتخاب‌شده پشتیبانی نمی‌شود: {language}"
        )

    def _build_initial_prompt(
        self,
        glossary: str,
    ) -> str | None:
        """
        Build Whisper initial prompt from glossary.
        """

        glossary = (glossary or "").strip()

        if not glossary:
            return None

        glossary = glossary[:1500]

        return (
            "واژگان و اصطلاحات تخصصی مورد استفاده در این فایل: "
            + glossary
        )

    def transcribe(
        self,
        audio_path: Path,
        language: str = "auto",
        glossary: str = "",
    ) -> TranscriptResult:
        """
        Transcribe audio using Faster-Whisper.
        """

        audio_path = Path(audio_path)

        if not audio_path.exists() or not audio_path.is_file():
            raise ASRError(
                "فایل صوتی برای تبدیل گفتار به متن پیدا نشد."
            )

        if audio_path.stat().st_size == 0:
            raise ASRError(
                "فایل صوتی خالی است."
            )

        model = self._load_model()

        requested_language = self._resolve_language(language)

        initial_prompt = self._build_initial_prompt(glossary)

        try:

            with self._inference_lock:

                segments_iterator, info = model.transcribe(
                    str(audio_path),

                    language=requested_language,

                    beam_size=self.settings.asr_beam_size,

                    word_timestamps=self.settings.asr_word_timestamps,

                    vad_filter=self.settings.asr_vad_filter,

                    initial_prompt=initial_prompt,

                    condition_on_previous_text=True,
                )

                transcript_segments: list[TranscriptSegment] = []

                text_parts: list[str] = []

                last_segment_end = 0.0

                for index, segment in enumerate(segments_iterator):

                    segment_text = segment.text.strip()

                    if not segment_text:
                        continue

                    start = max(
                        0.0,
                        float(segment.start),
                    )

                    end = max(
                        start,
                        float(segment.end),
                    )

                    transcript_segments.append(
                        TranscriptSegment(
                            id=len(transcript_segments),
                            start=round(start, 3),
                            end=round(end, 3),
                            text=segment_text,
                            speaker=None,
                        )
                    )

                    text_parts.append(segment_text)

                    last_segment_end = max(
                        last_segment_end,
                        end,
                    )

            full_text = " ".join(text_parts).strip()

            detected_language = getattr(
                info,
                "language",
                requested_language or "unknown",
            )

            language_probability = getattr(
                info,
                "language_probability",
                None,
            )

            duration = getattr(
                info,
                "duration",
                None,
            )

            if duration is None:
                duration = last_segment_end

            return TranscriptResult(
                language=detected_language,

                language_probability=(
                    float(language_probability)
                    if language_probability is not None
                    else None
                ),

                duration=(
                    round(float(duration), 3)
                    if duration is not None
                    else None
                ),

                text=full_text,

                segments=transcript_segments,
            )

        except ASRError:
            raise

        except Exception as exc:

            raise ASRError(
                f"خطا در تبدیل گفتار به متن: {exc}"
            ) from exc