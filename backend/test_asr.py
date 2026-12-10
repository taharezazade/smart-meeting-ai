from pathlib import Path

from src.asr.factory import ASRFactory
from src.schemas.transcript import TranscriptResult


AUDIO_FILE = Path(
    "storage/test/normalized.wav"
)


def main():

    print("\n========== WHISPER ASR TEST ==========\n")

    if not AUDIO_FILE.exists():

        print(f"Audio file not found: {AUDIO_FILE}")

        return

    print("[1] Initializing ASR engine...")

    engine = ASRFactory.get_engine()

    print("ASR Engine: OK")

    print("\n[2] Loading Whisper model and transcribing...")

    result: TranscriptResult = engine.transcribe(
        audio_path=AUDIO_FILE,
        language="fa",
        glossary="هوش مصنوعی، یادگیری ماشین، شبکه عصبی",
    )

    print("\n[3] Transcription completed.")

    print("\n========== TRANSCRIPTION RESULT ==========\n")

    print("Language:", result.language)

    print(
        "Language Probability:",
        result.language_probability,
    )

    print("Duration:", result.duration)

    print("\nFull Transcript:\n")

    print(result.text)

    print("\n========== SEGMENTS ==========\n")

    for segment in result.segments:

        print(
            f"[{segment.start:.2f}s - {segment.end:.2f}s] "
            f"{segment.text}"
        )

    output_file = Path(
        "storage/test/transcript.json"
    )

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file.write_text(
        result.model_dump_json(indent=2),
        encoding="utf-8",
    )

    print("\nJSON saved:", output_file)

    print("\n========== ASR TEST COMPLETED ==========\n")


if __name__ == "__main__":
    main()