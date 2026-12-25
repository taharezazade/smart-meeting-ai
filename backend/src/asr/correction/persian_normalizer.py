import re
import unicodedata


class PersianNormalizer:
    """Normalize Persian text without changing its meaning."""

    ARABIC_TO_PERSIAN = str.maketrans({
        "ي": "ی",
        "ى": "ی",
        "ك": "ک",
        "ة": "ه",
        "ۀ": "ه",
    })

    ARABIC_DIGITS = str.maketrans(
        "٠١٢٣٤٥٦٧٨٩",
        "۰۱۲۳۴۵۶۷۸۹",
    )

    ENGLISH_DIGITS = str.maketrans(
        "0123456789",
        "۰۱۲۳۴۵۶۷۸۹",
    )

    def normalize(self, text: str) -> str:
        if not text:
            return ""

        text = unicodedata.normalize("NFC", text)

        # Arabic characters
        text = text.translate(self.ARABIC_TO_PERSIAN)

        # Digits
        text = text.translate(self.ARABIC_DIGITS)
        text = text.translate(self.ENGLISH_DIGITS)

        # Remove unnecessary control characters
        text = text.replace("\u200e", "")
        text = text.replace("\u200f", "")

        # Normalize whitespace
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\s*\n\s*", "\n", text)

        # Normalize common Persian prefixes
        text = re.sub(
            r"\b(می|نمی)\s+",
            r"\1‌",
            text,
        )

        # Normalize common Persian suffixes
        text = re.sub(
            r"(?<=[\u0600-\u06FF])\s+(ها|های)\b",
            r"‌\1",
            text,
        )

        # Remove spaces before punctuation
        text = re.sub(
            r"\s+([،؛.!؟:])",
            r"\1",
            text,
        )

        # Add space after punctuation when needed
        text = re.sub(
            r"([،؛:])(?=[^\s])",
            r"\1 ",
            text,
        )

        # Remove repeated spaces
        text = re.sub(r" {2,}", " ", text)

        return text.strip()

    def normalize_transcript(self, transcript):
        """Normalize full transcript and individual segments."""

        normalized_segments = [
            segment.model_copy(
                update={
                    "text": self.normalize(segment.text)
                }
            )
            for segment in transcript.segments
        ]

        if normalized_segments:
            full_text = " ".join(
                segment.text
                for segment in normalized_segments
            )
        else:
            full_text = self.normalize(transcript.text)

        return transcript.model_copy(
            update={
                "text": full_text,
                "segments": normalized_segments,
            }
        )


persian_normalizer = PersianNormalizer()