from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # Application
    app_name: str = "Smart Meeting AI"
    app_env: str = "development"
    debug: bool = True

    host: str = "127.0.0.1"
    port: int = 8000

    api_v1_prefix: str = "/api/v1"

    # CORS
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ]
    )

    # Storage
    storage_path: Path = Path("storage")

    max_upload_size_mb: int = 500

    allowed_extensions: list[str] = Field(
        default_factory=lambda: [
            ".mp3",
            ".wav",
            ".m4a",
            ".ogg",
            ".flac",
            ".webm",
            ".mp4",
        ]
    )

    # Audio Processing
    audio_sample_rate: int = 16000
    audio_channels: int = 1

    audio_normalize: bool = True

    audio_chunk_duration: int = 300
    audio_chunk_overlap: int = 2

    # ASR
    asr_engine: str = "faster-whisper"

    asr_language: str = "auto"

    whisper_model: str = "small"
    whisper_device: str = "cpu"
    whisper_compute_type: str = "int8"

    asr_beam_size: int = 5
    asr_word_timestamps: bool = False
    asr_vad_filter: bool = True

    # Persian / English
    default_language: str = "fa"

    supported_languages: list[str] = Field(
        default_factory=lambda: [
            "fa",
            "en",
            "auto",
            "mixed",
        ]
    )

    # LLM
    llm_provider: str = "openai"
    llm_model: str = "gpt-4.1-mini"

    llm_api_key: str | None = None
    llm_base_url: str | None = None

    llm_temperature: float = 0.0
    llm_max_retries: int = 3

    llm_chunk_size: int = 12000

    # Gemini
    gemini_api_key: str | None = None
    gemini_model: str | None = None

    # Logging
    log_level: str = "INFO"
    log_file: Path = Path("logs/app.log")
    pdf_font_path: Path | None = None

    @property
    def max_upload_size_bytes(self) -> int:
        return self.max_upload_size_mb * 1024 * 1024

    @property
    def uploads_path(self) -> Path:
        return self.storage_path / "uploads"

    @property
    def meetings_path(self) -> Path:
        return self.storage_path / "meetings"

    @property
    def processed_path(self) -> Path:
        return self.storage_path / "processed"

    def create_storage_directories(self) -> None:

        directories = [
            self.storage_path,
            self.uploads_path,
            self.meetings_path,
            self.processed_path,
            self.log_file.parent,
        ]

        for directory in directories:
            directory.mkdir(
                parents=True,
                exist_ok=True,
            )


@lru_cache(maxsize=1)
def get_settings() -> Settings:

    settings = Settings()

    settings.create_storage_directories()

    return settings