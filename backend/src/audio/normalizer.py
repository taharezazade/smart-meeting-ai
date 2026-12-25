import shutil
import subprocess
from pathlib import Path

from src.config.settings import get_settings


class AudioNormalizationError(Exception):
    """Raised when audio normalization fails."""


class AudioNormalizer:
    def __init__(self):
        self.settings = get_settings()

    def normalize(self, input_path: Path, output_path: Path | None = None) -> Path:
        input_path = Path(input_path)
        if not input_path.is_file():
            raise AudioNormalizationError("فایل صوتی ورودی معتبر نیست.")
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise AudioNormalizationError("FFmpeg نصب نیست یا در PATH سیستم قرار ندارد.")
        if output_path is None:
            output_path = self.settings.processed_path / f"{input_path.stem}_normalized.wav"
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        command = [ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", str(input_path), "-map", "0:a:0", "-af", "loudnorm=I=-23:TP=-2:LRA=7", "-ac", str(self.settings.audio_channels), "-ar", str(self.settings.audio_sample_rate), "-c:a", "pcm_s16le", str(output_path)]
        try:
            result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=7200, check=False)
            if result.returncode or not output_path.is_file() or output_path.stat().st_size == 0:
                raise AudioNormalizationError(result.stderr.strip() or "نرمال‌سازی صدا ناموفق بود.")
            return output_path
        except subprocess.TimeoutExpired as exc:
            raise AudioNormalizationError("زمان مجاز نرمال‌سازی به پایان رسید.") from exc
        except OSError as exc:
            raise AudioNormalizationError(f"اجرای FFmpeg ناموفق بود: {exc}") from exc
        except Exception:
            output_path.unlink(missing_ok=True)
            raise
