from re import fullmatch
from typing import Annotated, Literal

from pydantic import AfterValidator, Field, SecretStr, model_validator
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
    web_origin: str | None = None
    auth_service_secret: SecretStr | None = Field(default=None, repr=False)

    @model_validator(mode="after")
    def validate_local_auth_configuration(self) -> "Settings":
        if self.web_origin is None and self.auth_service_secret is None:
            return self
        if self.environment not in {"development", "test"}:
            raise ValueError(
                "Application authentication is available for local verification only."
            )
        if (
            self.web_origin is None
            or not fullmatch(r"https://127\.0\.0\.1:[1-9][0-9]{0,4}", self.web_origin)
            or int(self.web_origin.rsplit(":", 1)[1]) > 65535
            or self.auth_service_secret is None
            or not fullmatch(
                r"[0-9a-fA-F]{64}", self.auth_service_secret.get_secret_value()
            )
        ):
            raise ValueError(
                "Local session verification is missing a valid origin or credential."
            )
        return self


class MigrationSettings(EnvironmentSettings):
    migration_database_url: DatabaseURL = Field(repr=False)
