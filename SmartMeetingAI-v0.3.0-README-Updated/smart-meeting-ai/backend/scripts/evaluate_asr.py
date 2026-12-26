"""Run a real Faster-Whisper evaluation against a human-verified reference.

Usage (from backend/):
  python scripts/evaluate_asr.py --audio storage/test/sample.wav --reference storage/test/sample.txt --language fa
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.asr.factory import ASRFactory  # noqa: E402
from src.config.settings import get_settings  # noqa: E402


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    replacements = str.maketrans({"ي": "ی", "ى": "ی", "ك": "ک", "ۀ": "ه", "ة": "ه"})
    text = text.translate(replacements)
    text = re.sub(r"[\u064b-\u065f\u0670\u0640]", "", text)
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    return " ".join(text.split()).strip()


def edit_distance(reference: list[str], hypothesis: list[str]) -> int:
    previous = list(range(len(hypothesis) + 1))
    for i, ref_token in enumerate(reference, 1):
        current = [i]
        for j, hyp_token in enumerate(hypothesis, 1):
            current.append(min(
                current[-1] + 1,
                previous[j] + 1,
                previous[j - 1] + (ref_token != hyp_token),
            ))
        previous = current
    return previous[-1]


def error_rate(reference: str, hypothesis: str, unit: str) -> float:
    ref = list(reference) if unit == "char" else reference.split()
    hyp = list(hypothesis) if unit == "char" else hypothesis.split()
    if not ref:
        return 0.0 if not hyp else 1.0
    return edit_distance(ref, hyp) / len(ref)


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate real Faster-Whisper output.")
    parser.add_argument("--audio", required=True, type=Path)
    parser.add_argument("--reference", required=True, type=Path)
    parser.add_argument("--language", default="fa", choices=["fa", "en", "auto", "mixed"])
    parser.add_argument("--glossary", default="")
    parser.add_argument("--output", type=Path, default=Path("storage/evaluations"))
    args = parser.parse_args()

    audio = args.audio.resolve()
    reference_file = args.reference.resolve()
    if not audio.is_file() or not reference_file.is_file():
        parser.error("Audio and reference files must both exist.")

    settings = get_settings()
    started = time.perf_counter()
    result = ASRFactory.get_engine().transcribe(audio, args.language, args.glossary)
    elapsed = time.perf_counter() - started

    reference = normalize(reference_file.read_text(encoding="utf-8-sig"))
    hypothesis = normalize(result.text)
    wer = error_rate(reference, hypothesis, "word")
    cer = error_rate(reference, hypothesis, "char")
    audio_seconds = result.duration or 0.0

    report = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "audio": str(audio),
        "reference": str(reference_file),
        "language_requested": args.language,
        "language_detected": result.language,
        "language_probability": result.language_probability,
        "model": settings.whisper_model,
        "device": settings.whisper_device,
        "compute_type": settings.whisper_compute_type,
        "beam_size": settings.asr_beam_size,
        "vad_filter": settings.asr_vad_filter,
        "audio_duration_seconds": audio_seconds,
        "inference_seconds": round(elapsed, 3),
        "real_time_factor": round(elapsed / audio_seconds, 4) if audio_seconds else None,
        "wer": round(wer, 6),
        "cer": round(cer, 6),
        "reference_normalized": reference,
        "hypothesis_normalized": hypothesis,
        "hypothesis_raw": result.text,
        "segments": [segment.model_dump(mode="json") for segment in result.segments],
    }

    args.output.mkdir(parents=True, exist_ok=True)
    output_file = args.output / f"asr-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
    output_file.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Model: {settings.whisper_model} | device={settings.whisper_device} | compute={settings.whisper_compute_type}")
    print(f"Detected: {result.language} ({result.language_probability})")
    print(f"Duration: {audio_seconds:.2f}s | inference: {elapsed:.2f}s")
    print(f"RTF: {report['real_time_factor']} | WER: {wer:.2%} | CER: {cer:.2%}")
    print(f"Report: {output_file}")
    print("\nTRANSCRIPT\n----------\n" + result.text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
