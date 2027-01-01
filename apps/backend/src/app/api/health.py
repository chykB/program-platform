from typing import Literal

from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.api.boundary import problem_response, problem_responses
from app.platform.database import database_is_ready

router = APIRouter(prefix="/health", tags=["health"])


class HealthStatus(BaseModel):
    status: Literal["live", "ready"]


@router.get("/live")
def liveness() -> HealthStatus:
    return HealthStatus(status="live")


@router.get("/ready", response_model=HealthStatus, responses=problem_responses([503]))
def readiness(request: Request, response: Response) -> HealthStatus | JSONResponse:
    if request.app.state.ready and database_is_ready(request.app.state.database_engine):
        response.headers["Cache-Control"] = "no-store"
        return HealthStatus(status="ready")

    problem = problem_response(
        request, 503, safe_detail="The API or its database is not ready."
    )
    problem.headers["Cache-Control"] = "no-store"
    return problem
