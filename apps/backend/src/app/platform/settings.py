from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="PROGRAM_PLATFORM_",
        hide_input_in_errors=True,
    )

    environment: Literal["development", "test", "staging", "production"]
