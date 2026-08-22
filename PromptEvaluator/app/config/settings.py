from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    llm_provider: str = "mock"
    openai_api_key: str | None = None
    llm_model: str = "gpt-4.1-mini"
    llm_temperature: float = Field(default=0, ge=0, le=2)
    llm_max_tokens: int = Field(default=2500, ge=100, le=10000)
    max_prompt_chars: int = Field(default=20000, ge=100, le=100000)
    log_prompts: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
