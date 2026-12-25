"""PyInstaller entry point for the Tauri desktop sidecar."""
import uvicorn

from src.config.settings import get_settings

if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run("src.api.main:app", host="127.0.0.1", port=settings.port, log_level=settings.log_level.lower())
