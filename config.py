from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    bot_token:str = Field(validation_alias="BOT_TOKEN")
    log_level:str = "INFO"

    webapp_url:str

    telethon_miron:str = "none"

    @field_validator("bot_token")
    @classmethod
    def token_not_empty(cls, v:str)-> str:
        v = v.strip()
        if not v:
            raise ValueError("BOT_TOKEN пустой — заполните .env")
        return v

settings = Settings()