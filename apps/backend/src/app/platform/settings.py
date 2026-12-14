from typing import Annotated, Literal

from pydantic import AfterValidator, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError


def validate_database_url(value: str) -> str:
    try:
        url = make_url(value)
    except (ArgumentError, ValueError):
        raise ValueError(
            "Use a valid PostgreSQL URL with the psycopg driver."
        ) from None
    if url.drivername != "postgresql+psycopg":
        raise ValueError("The database URL must use postgresql+psycopg.")
    if not url.username or not url.database or not (url.host or url.query.get("host")):
        raise ValueError("Specify a database user, database name and host or socket.")
    return value


DatabaseURL = Annotated[str, AfterValidator(validate_database_url)]


class EnvironmentSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="PROGRAM_PLATFORM_",
        hide_input_in_errors=True,
    )


class Settings(EnvironmentSettings):
    environment: Literal["development", "test", "staging", "production"]
    database_url: DatabaseURL = Field(repr=False)


class MigrationSettings(EnvironmentSettings):
    migration_database_url: DatabaseURL = Field(repr=False)
