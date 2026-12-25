import json
import os
from typing import Any

from openai import OpenAI

from src.asr.correction.base import BaseTranscriptCorrector
from src.schemas.transcript import TranscriptResult


class TranscriptCorrectionError(Exception):
    """Raised when transcript correction fails."""


class LLMTranscriptCorrector(BaseTranscriptCorrector):
    """Correct ASR transcription using an LLM."""

    SYSTEM_PROMPT = """
You are a professional Persian ASR transcript correction engine.

Your task is to correct speech recognition errors in Persian transcripts.

STRICT RULES:

1. Preserve the original meaning completely.
2. Do not summarize or rewrite the transcript.
3. Do not add information that is not present in the input.
4. Do not remove meaningful words or sentences.
5. Correct obvious phonetic and spelling recognition errors.
6. Use natural and standard Persian orthography.
7. Preserve English technical terms when appropriate.
8. Use the provided glossary to identify technical vocabulary.
9. Do not translate English terms unless necessary.
10. If a word is ambiguous, preserve the original word.
11. Preserve the order of all segments.
12. Return exactly the same segment IDs.
13. Never modify timestamps.
14. Do not merge or split segments.

IMPORTANT:
This is transcript correction, not content generation.

Return only valid JSON in this structure:

{
    "segments": [
        {
            "id": 0,
            "text": "Corrected text"
        }
    ]
}
"""

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
        batch_size: int = 30,
    ):
        self.api_key = api_key or os.getenv("LLM_API_KEY")
        self.model = model or os.getenv(
            "LLM_MODEL",
            "gpt-4.1-mini",
        )

        self.base_url = base_url or os.getenv("LLM_BASE_URL")

        self.batch_size = batch_size

        if not self.api_key:
            raise TranscriptCorrectionError(
                "LLM_API_KEY تنظیم نشده است."
            )

        client_options: dict[str, Any] = {
            "api_key": self.api_key,
            "timeout": 120.0,
            "max_retries": 2,
        }

        if self.base_url:
            client_options["base_url"] = self.base_url

        self.client = OpenAI(**client_options)

    def _build_user_prompt(
        self,
        segments: list[dict],
        glossary: str,
    ) -> str:

        payload = {
            "glossary": glossary,
            "segments": segments,
        }

        return (
            "Correct the following Persian ASR transcript.\n"
            "Use the glossary when relevant.\n"
            "Preserve every segment ID.\n"
            "Return JSON only.\n\n"
            + json.dumps(
                payload,
                ensure_ascii=False,
            )
        )

    def _correct_batch(
        self,
        segments: list[dict],
        glossary: str,
    ) -> dict[int, str]:

        prompt = self._build_user_prompt(
            segments=segments,
            glossary=glossary,
        )

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                temperature=0,
                response_format={
                    "type": "json_object"
                },
                messages=[
                    {
                        "role": "system",
                        "content": self.SYSTEM_PROMPT,
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            content = response.choices[0].message.content

            if not content:
                raise ValueError("Empty LLM response.")

            data = json.loads(content)

            returned_segments = data.get("segments")

            if not isinstance(returned_segments, list):
                raise ValueError(
                    "Invalid segments structure."
                )

            expected_ids = {
                item["id"]
                for item in segments
            }

            corrected: dict[int, str] = {}

            for item in returned_segments:

                segment_id = item.get("id")
                segment_text = item.get("text")

                if (
                    not isinstance(segment_id, int)
                    or segment_id not in expected_ids
                    or not isinstance(segment_text, str)
                    or not segment_text.strip()
                ):
                    raise ValueError(
                        "Invalid corrected segment."
                    )

                if segment_id in corrected:
                    raise ValueError(
                        "Duplicate segment ID."
                    )

                corrected[segment_id] = segment_text.strip()

            if set(corrected) != expected_ids:
                raise ValueError(
                    "LLM changed the number of segments."
                )

            return corrected

        except Exception as exc:

            raise TranscriptCorrectionError(
                f"اصلاح متن توسط LLM ناموفق بود: {exc}"
            ) from exc

    def correct(
        self,
        transcript: TranscriptResult,
        glossary: str = "",
    ) -> TranscriptResult:

        if not transcript.segments:
            raise TranscriptCorrectionError(
                "Transcript has no segments."
            )

        corrected_segments = []

        for start in range(
            0,
            len(transcript.segments),
            self.batch_size,
        ):

            batch = transcript.segments[
                start:start + self.batch_size
            ]

            payload = [
                {
                    "id": segment.id,
                    "text": segment.text,
                }
                for segment in batch
            ]

            corrected_map = self._correct_batch(
                segments=payload,
                glossary=glossary,
            )

            for segment in batch:

                corrected_segments.append(
                    segment.model_copy(
                        update={
                            "text": corrected_map[segment.id]
                        }
                    )
                )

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