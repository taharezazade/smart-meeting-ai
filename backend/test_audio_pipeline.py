from pathlib import Path

from src.audio.validator import audio_validator
from src.audio.converter import audio_converter
from src.audio.normalizer import audio_normalizer


UPLOAD_DIR = Path("storage/uploads")
TEST_DIR = Path("storage/test")

SUPPORTED_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".ogg",
    ".flac",
    ".webm",
    ".mp4",
}


def main():

    print("\n========== AUDIO PIPELINE TEST ==========\n")

    # Find uploaded files
    files = [
        file
        for file in UPLOAD_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    ] if UPLOAD_DIR.exists() else []

    if not files:
        print("ERROR: No supported audio/video files found.")
        print(f"Please upload a file into: {UPLOAD_DIR}")
        return

    # Select newest file
    input_file = max(
        files,
        key=lambda file: file.stat().st_mtime,
    )

    TEST_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    print(f"Input file: {input_file}")
    print(f"File size: {input_file.stat().st_size / 1024 / 1024:.2f} MB")

    # 1. Validation
    print("\n[1] Validating input file...")

    validated_file = audio_validator.validate(
        input_file,
        original_filename=input_file.name,
    )

    print("Validation: OK")

    # 2. Conversion
    print("\n[2] Converting audio to WAV...")

    converted_file = audio_converter.convert_to_wav(
        validated_file,
        TEST_DIR / "converted.wav",
    )

    print(f"Conversion: OK -> {converted_file}")

    # 3. Normalization
    print("\n[3] Normalizing audio...")

    normalized_file = audio_normalizer.normalize(
        converted_file,
        TEST_DIR / "normalized.wav",
    )

    print(f"Normalization: OK -> {normalized_file}")

    print("\n========== PIPELINE COMPLETED ==========\n")


if __name__ == "__main__":
    main()