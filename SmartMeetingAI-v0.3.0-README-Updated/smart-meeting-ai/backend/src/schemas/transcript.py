from pydantic import BaseModel, Field, ConfigDict, model_validator


class TranscriptSegment(BaseModel):
    """
    A single timestamped transcript segment.
    """

    model_config = ConfigDict(
        extra="ignore",
    )

    id: int

    start: float = Field(
        ge=0,
    )

    end: float = Field(
        ge=0,
    )

    text: str

    speaker: str | None = None

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.end < self.start:
            raise ValueError("زمان پایان بخش نمی‌تواند قبل از زمان شروع باشد.")
        return self


class TranscriptResult(BaseModel):
    """
    Complete speech recognition result.
    """

    model_config = ConfigDict(
        extra="ignore",
    )

    language: str

    language_probability: float | None = Field(
        default=None,
        ge=0,
        le=1,
    )

    duration: float | None = Field(
        default=None,
        ge=0,
    )

    text: str

    segments: list[TranscriptSegment] = Field(
        default_factory=list,
    )