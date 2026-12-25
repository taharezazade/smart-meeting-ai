$ErrorActionPreference = "Stop"
$BackendRoot = Split-Path -Parent $PSScriptRoot
$ProjectRoot = Split-Path -Parent $BackendRoot
$Target = "x86_64-pc-windows-msvc"
$BinaryDir = Join-Path $ProjectRoot "frontend/src-tauri/binaries"

Set-Location $BackendRoot
if (-not (Test-Path ".venv/Scripts/python.exe")) {
    throw "Create backend/.venv with Python 3.11 or 3.12 and install: pip install -e .[dev] pyinstaller"
}
& .venv/Scripts/python.exe -m PyInstaller --noconfirm --clean --onefile --name smart-meeting-backend desktop_entry.py --collect-all faster_whisper --collect-all ctranslate2 --collect-all tokenizers --collect-all av --hidden-import src.api.main
if ($LASTEXITCODE -ne 0) { throw "PyInstaller failed." }
New-Item -ItemType Directory -Force -Path $BinaryDir | Out-Null
$Destination = Join-Path $BinaryDir "smart-meeting-backend-$Target.exe"
Copy-Item -Force "dist/smart-meeting-backend/smart-meeting-backend.exe" $Destination
Write-Host "Sidecar created: $Destination"
Write-Host "The one-file sidecar is ready for Tauri bundling."
