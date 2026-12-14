from typing import Literal
from uuid import UUID, uuid4

from fastapi import APIRouter, Request, Response, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

router = APIRouter(prefix="/health", tags=["health"])


class HealthStatus(BaseModel):
    status: Literal["live", "ready"]


class ReadinessProblem(BaseModel):
    type: str = "about:blank"
    title: str = "Service Unavailable"
    status: Literal[503] = 503
    detail: str = "The API has not completed startup or is shutting down."
    correlation_id: UUID


@router.get("/live")
def liveness() -> HealthStatus:
    return HealthStatus(status="live")


@router.get(
    "/ready",
    response_model=HealthStatus,
    responses={
        503: {
            "description": "The API is not ready to serve requests.",
            "content": {
                "application/problem+json": {
                    "schema": ReadinessProblem.model_json_schema(),
                },
            },
        },
    },
)
def readiness(request: Request, response: Response) -> HealthStatus | JSONResponse:
    if request.app.state.ready:
        response.headers["Cache-Control"] = "no-store"
        return HealthStatus(status="ready")

    problem = ReadinessProblem(correlation_id=uuid4())
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        media_type="application/problem+json",
        content=problem.model_dump(mode="json"),
        headers={
            "Cache-Control": "no-store",
            "X-Correlation-ID": str(problem.correlation_id),
        },
    )
