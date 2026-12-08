from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

cors_origins: list[str] = Field(
    default_factory=lambda: [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
)
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Smart Meeting & Audio Intelligence Pipeline"
    app_env: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"
    host: str = "127.0.0.1"
    port: int = 8000
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:5173"])

    asr_engine: str = "faster-whisper"
    whisper_model: str = "large-v3"
    whisper_device: str = "auto"
    whisper_compute_type: str = "int8"
    asr_language: str = "auto"
    asr_beam_size: int = 5
    asr_word_timestamps: bool = False

    audio_sample_rate: int = 16000
    audio_channels: int = 1
    audio_chunk_duration: int = 300
    audio_chunk_overlap: int = 2
    audio_vad_enabled: bool = True
    audio_vad_engine: str = "silero"

    default_language: str = "fa"
    llm_provider: str = "openai"
    llm_model: str = "gpt-4.1-mini"
    llm_api_key: str | None = None
    llm_base_url: str | None = None
    llm_temperature: float = 0.0
    llm_max_retries: int = 3
    llm_chunk_size: int = 12000
    gemini_api_key: str | None = None
    gemini_model: str | None = None

    storage_path: Path = Path("storage")
    max_upload_size_mb: int = 500
    log_level: str = "INFO"
    log_file: str = "logs/app.log"


@lru_cache
def get_settings() -> Settings:
    return Settings()
