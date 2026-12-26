import shutil
import sys

print(f"Python: {sys.version.split()[0]}")
ffmpeg = shutil.which("ffmpeg")
print(f"FFmpeg: {ffmpeg or 'NOT FOUND - install FFmpeg and add it to PATH'}")
raise SystemExit(0 if ffmpeg else 1)
