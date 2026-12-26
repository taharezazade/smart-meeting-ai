# Real ASR evaluation

The repository cannot claim real Whisper accuracy based on stub-engine integration tests. Run the benchmark on the target Windows machine with its actual CPU/GPU, model, CTranslate2 build and audio corpus.

## Corpus format

Keep each reference as UTF-8 plain text, manually verified against the corresponding recording. Example:

```text
backend/storage/test/fa-meeting-01.wav
backend/storage/test/fa-meeting-01.txt
```

Include clean Persian, noisy Persian, Persian with English technical terms, English, multiple speakers and long recordings. Do not use machine-generated references as ground truth. Ensure consent and remove sensitive meeting content before storing samples in the repository.

## Run

```powershell
cd backend
.venv\Scripts\Activate.ps1
python scripts/evaluate_asr.py --audio storage/test/fa-meeting-01.wav --reference storage/test/fa-meeting-01.txt --language fa
```

The JSON report records model/runtime settings, detected language, inference time, real-time factor (RTF), WER and CER. Lower WER/CER is better; compare only reports generated with the same normalized corpus and scoring rules. Review raw transcript errors manually, especially Persian half-space, names, acronyms, numbers and code-switching.

For fair model selection, run at least three representative files per language/domain and compare `small`, `medium` and `large-v3` under memory-safe settings. Record peak RAM/VRAM externally. Do not assume `device=auto` uses CUDA; confirm the runtime in the logs and benchmark report.
