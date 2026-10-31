from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    DEBUG: bool = False
    TESTING: bool = False
    SECRET_KEY_FOR_TG_BOT: str = None
    SECRET_KEY_FOR_TOKEN: str = None
    PHONE_NUMBER_1: str = None
    PHONE_NUMBER_2: str = None
    API_KEY_SMS_SEND: str = None

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8"
    )


settings = Settings()
