from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    DEBUG: bool = False
    TESTING: bool = False
    SECRET_KEY_FOR_TG_BOT: str = None
    SECRET_KEY_FOR_TOKEN: str = None
    DATABASE_URL: str = None
    TEST_DATABASE_URL: str = None
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
