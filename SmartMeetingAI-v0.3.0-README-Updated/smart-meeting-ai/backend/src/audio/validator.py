from pathlib import Path

from src.config.settings import get_settings


class AudioValidationError(Exception):
    """Raised when an uploaded audio file is invalid."""


class AudioValidator:

    def __init__(self):
        self.settings = get_settings()

    def validate(
        self,
        file_path: Path,
        original_filename: str | None = None,
    ) -> Path:
        """
        Validate an audio or video file.

        Checks:
        - File existence
        - File type
        - File extension
        - File size
        - Empty files
        """

        file_path = Path(file_path)

        if not file_path.exists():
            raise AudioValidationError(
                "فایل موردنظر پیدا نشد."
            )

        if not file_path.is_file():
            raise AudioValidationError(
                "مسیر انتخاب‌شده یک فایل معتبر نیست."
            )

        filename = original_filename or file_path.name

        extension = Path(filename).suffix.lower()

        if extension not in self.settings.allowed_extensions:
            raise AudioValidationError(
                f"فرمت فایل {extension} پشتیبانی نمی‌شود."
            )

        file_size = file_path.stat().st_size

        if file_size == 0:
            raise AudioValidationError(
                "فایل ارسالی خالی است."
            )

        if file_size > self.settings.max_upload_size_bytes:
            max_size = self.settings.max_upload_size_mb

            raise AudioValidationError(
                f"حجم فایل نباید بیشتر از {max_size} مگابایت باشد."
            )

        return file_path


audio_validator = AudioValidator()