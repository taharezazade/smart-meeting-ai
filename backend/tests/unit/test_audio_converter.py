import shutil
import subprocess

import pytest

from src.audio.converter import AudioConverter


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="FFmpeg is not installed")
def test_convert_generated_audio_to_wav(tmp_path):
    source = tmp_path / "tone.wav"
    generated = subprocess.run(
        [shutil.which("ffmpeg"), "-hide_banner", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=0.25", str(source)],
        capture_output=True,
    )
    assert generated.returncode == 0
    target = tmp_path / "converted.wav"
    result = AudioConverter().convert_to_wav(source, target)
    assert result.exists()
    assert result.stat().st_size > 44
