from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.boundary import install_api_boundary
from app.api.health import router as health_router
from app.api.session import router as session_router
from app.platform.database import create_database_engine
from app.platform.settings import Settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.ready = True
    try:
        yield
    finally:
        app.state.ready = False
        app.state.database_engine.dispose()


def create_app(settings: Settings | None = None) -> FastAPI:
    # The settings model loads required values from the process environment.
    if settings is None:
        settings = Settings.model_validate({})
    openapi_url = (
        "/openapi.json" if settings.environment in {"development", "test"} else None
    )
    app = FastAPI(
        title="Program Platform API",
        openapi_url=openapi_url,
        docs_url=None,
        redoc_url=None,
        lifespan=lifespan,
    )
    app.state.ready = False
    app.state.settings = settings
    app.state.database_engine = create_database_engine(settings.database_url)
    app.include_router(health_router)
    if settings.web_origin is not None:
        app.include_router(session_router)
    install_api_boundary(app)
    return app
