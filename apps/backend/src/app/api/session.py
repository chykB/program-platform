import asyncio
from datetime import UTC, datetime
from http.client import HTTPException
from re import fullmatch
from typing import Annotated, Literal
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, build_opener
from urllib.request import Request as UpstreamRequest

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, Response
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

from app.api.boundary import problem_response, problem_responses
from app.api.contracts import LOCAL_SESSION_SCHEME, SESSION_COOKIE_NAME
from app.platform.settings import Settings

router = APIRouter()
COOKIE = SESSION_COOKIE_NAME + "="
NO_STORE = {"Cache-Control": "private, no-store"}
Identifier = Annotated[str, Field(min_length=1, max_length=128)]


class VerifiedSession(BaseModel):
    model_config = ConfigDict(extra="forbid")

    accountId: Identifier
    sessionId: Identifier
    active: bool = Field(strict=True)
    emailVerified: bool = Field(strict=True)
    expiresAt: AwareDatetime
    passwordVerifiedAt: AwareDatetime | None
    mfaVerifiedAt: AwareDatetime | None


class SessionIdentity(BaseModel):
    accountId: Identifier


class WorkspaceAccess(BaseModel):
    staffSecurity: bool


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl) -> None:
        return None


def verify_session(
    origin: str, secret: str, cookie: str
) -> tuple[Literal[200, 401, 503], VerifiedSession | None]:
    try:
        request = UpstreamRequest(
            origin + "/api/internal/session",
            method="POST",
            headers={"Cookie": cookie, "X-Program-Auth-Service": secret},
        )
        with build_opener(ProxyHandler({}), NoRedirect).open(
            request, timeout=3
        ) as response:
            if (
                response.status != 200
                or response.headers.get_content_type() != "application/json"
            ):
                return 503, None
            body = response.read(4097)
            if len(body) > 4096:
                return 503, None
            session = VerifiedSession.model_validate_json(body)
    except HTTPError as error:
        status = error.code
        error.close()
        return (401 if status == 401 else 503), None
    except (URLError, OSError, HTTPException, ValueError):
        return 503, None

    if session.expiresAt <= datetime.now(UTC):
        return 401, None
    return 200, session


async def _verified_identity(request: Request) -> VerifiedSession | JSONResponse:
    if request.headers.get("origin"):
        return problem_response(request, 403)
    cookies = [
        part.strip()
        for header in request.headers.getlist("cookie")
        for part in header.split(";")
        if part.strip().startswith(COOKIE)
    ]
    if len(cookies) != 1 or not fullmatch(
        COOKIE + r"[A-Za-z0-9._%+\-/=]{1,1000}", cookies[0]
    ):
        return problem_response(request, 401)

    settings: Settings = request.app.state.settings
    if settings.web_origin is None or settings.auth_service_secret is None:
        return problem_response(request, 503)
    status, session = await asyncio.to_thread(
        verify_session,
        settings.web_origin,
        settings.auth_service_secret.get_secret_value(),
        cookies[0],
    )
    if status != 200 or session is None:
        return problem_response(request, 503 if status == 200 else status)
    if not session.active or not session.emailVerified:
        return problem_response(request, 403)
    return session


@router.get(
    "/api/v1/session",
    response_model=SessionIdentity,
    responses=problem_responses([401, 403, 503]),
    summary="Verify the local first-party session",
    openapi_extra={"security": [{LOCAL_SESSION_SCHEME: []}]},
)
async def current_session(
    request: Request, response: Response
) -> SessionIdentity | JSONResponse:
    session = await _verified_identity(request)
    if isinstance(session, JSONResponse):
        return session
    response.headers.update(NO_STORE)
    return SessionIdentity(accountId=session.accountId)


@router.get(
    "/api/v1/workspace",
    response_model=WorkspaceAccess,
    responses=problem_responses([401, 403, 503]),
    summary="Determine access to the local workspace shell",
    openapi_extra={"security": [{LOCAL_SESSION_SCHEME: []}]},
)
async def workspace_access(
    request: Request, response: Response
) -> WorkspaceAccess | JSONResponse:
    session = await _verified_identity(request)
    if isinstance(session, JSONResponse):
        return session
    now = datetime.now(UTC)
    password = session.passwordVerifiedAt
    mfa = session.mfaVerifiedAt
    # Assurance only gates navigation to the staff member's own account security.
    # Domain access and management still require independent scoped policy checks.
    response.headers.update(NO_STORE)
    return WorkspaceAccess(
        staffSecurity=password is not None
        and mfa is not None
        and password <= now
        and mfa <= now
    )
