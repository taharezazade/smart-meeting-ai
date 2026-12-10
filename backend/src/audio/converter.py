import shutil
import subprocess

from pathlib import Path

from src.config.settings import get_settings


class AudioConversionError(Exception):
    """Raised when audio conversion fails."""


class AudioConverter:

    def __init__(self):
        self.settings = get_settings()

        self.ffmpeg_path = shutil.which("ffmpeg")

        if not self.ffmpeg_path:
            raise AudioConversionError(
                "FFmpeg نصب نیست یا در PATH سیستم قرار ندارد."
            )

    def convert_to_wav(
        self,
        input_path: Path,
        output_path: Path | None = None,
    ) -> Path:

        input_path = Path(input_path)

        if not input_path.exists() or not input_path.is_file():
            raise AudioConversionError(
                "فایل ورودی معتبر نیست."
            )

        if output_path is None:
            output_path = (
                self.settings.processed_path
                / f"{input_path.stem}.wav"
            )

        output_path = Path(output_path)

        if output_path.suffix.lower() != ".wav":
            raise AudioConversionError(
                "فرمت خروجی باید WAV باشد."
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        command = [
            self.ffmpeg_path,
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(input_path),
            "-map",
            "0:a:0",
            "-vn",
            "-ac",
            str(self.settings.audio_channels),
            "-ar",
            str(self.settings.audio_sample_rate),
            "-c:a",
            "pcm_s16le",
            str(output_path),
        ]

        try:

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=7200,
                check=False,
            )

            if result.returncode != 0:

                error_message = result.stderr.strip()

                raise AudioConversionError(
                    error_message or "تبدیل فایل صوتی ناموفق بود."
                )

            if not output_path.exists() or output_path.stat().st_size == 0:

                raise AudioConversionError(
                    "فایل WAV خروجی ایجاد نشد."
                )

            return output_path

        except subprocess.TimeoutExpired as exc:

            raise AudioConversionError(
                "زمان مجاز تبدیل فایل به پایان رسید."
            ) from exc

        except OSError as exc:

            raise AudioConversionError(
                f"اجرای FFmpeg با خطا مواجه شد: {exc}"
            ) from exc

        except Exception:

            if output_path.exists():
                output_path.unlink(missing_ok=True)

            raise


audio_converter = AudioConverter()