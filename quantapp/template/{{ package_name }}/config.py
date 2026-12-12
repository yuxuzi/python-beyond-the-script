"""The one place where environment variables become typed settings (Chapter 6)."""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="QUANTAPP_",
        env_file=".env",
        extra="forbid",
    )

    data_dir: Path = Path("data")
    signal_window: int = Field(default=20, ge=2, le=252)
    log_level: str = "INFO"
