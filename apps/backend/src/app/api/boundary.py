"""Normalize FastAPI errors and assign an identifier to each request."""

from collections.abc import Awaitable, Callable, Iterable
from http import HTTPStatus
from logging import getLogger
from typing import Any, Literal
from uuid import UUID, uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from pydantic.json_schema import models_json_schema
from starlette.exceptions import HTTPException

from app.api.contracts import (
    CORRELATION_HEADER,
    LOCAL_SESSION_SCHEME,
    PROBLEM_MEDIA_TYPE,
    PROBLEM_SCHEMA,
    SESSION_COOKIE_NAME,
    OperationAccepted,
    OperationStatus,
    PageInfo,
    PageQuery,
    ProblemDetails,
    ValidationIssue,
)

logger = getLogger(__name__)

SAFE_DETAILS = {
    400: "The request could not be processed.",
    401: "Sign in to continue.",
    403: "You do not have permission to perform this operation.",
    404: "The requested resource was not found.",
    409: "The request conflicts with the current state of the resource.",
    422: "Check the request fields and try again.",
    429: "Too many requests. Try again later.",
    500: "The server could not complete the request.",
    503: "The service is temporarily unavailable. Try again later.",
}


def problem_response(
    request: Request,
    status: int,
    *,
    safe_detail: str | None = None,
    errors: list[ValidationIssue] | None = None,
) -> JSONResponse:
    try:
        title = HTTPStatus(status).phrase
    except ValueError:
        title = "Request failed"
    problem = ProblemDetails(
        type="about:blank",
        title=title,
        status=status,
        detail=safe_detail
        or SAFE_DETAILS.get(status, "The request could not be completed."),
        correlation_id=get_correlation_id(request),
        errors=errors,
    )
    return JSONResponse(
        problem.model_dump(mode="json", exclude_none=True),
        status_code=status,
        media_type=PROBLEM_MEDIA_TYPE,
        headers={"Cache-Control": "private, no-store"},
    )


def problem_responses(statuses: Iterable[int]) -> dict[int | str, dict[str, object]]:
    return {
        status: {
            "description": HTTPStatus(status).phrase,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": PROBLEM_SCHEMA}},
        }
        for status in statuses
    }


def get_correlation_id(request: Request) -> UUID:
    return request.state.correlation_id


async def correlate_request(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    correlation_id = uuid4()
    request.state.correlation_id = correlation_id
    try:
        response = await call_next(request)
    # The final HTTP boundary must render even unexpected failures without logging their text.
    except Exception:  # noqa: BLE001
        logger.error("Unhandled API failure, correlation_id=%s", correlation_id)
        response = problem_response(request, 500)
    response.headers[CORRELATION_HEADER] = str(correlation_id)
    return response


async def validation_problem(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    issues: list[ValidationIssue] = []
    for error in exc.errors():
        loc = error.get("loc", ())
        source = loc[0] if loc else "request"
        if source not in ("path", "query", "header", "cookie", "body"):
            source = "request"
        code: Literal["required", "invalid", "out_of_bounds", "unknown_field"] = (
            "invalid"
        )
        if error["type"] == "missing":
            code = "required"
        elif error["type"] == "extra_forbidden":
            code = "unknown_field"
        elif error["type"] in {
            "greater_than_equal",
            "less_than_equal",
            "string_too_long",
            "string_too_short",
        }:
            code = "out_of_bounds"
        issue = ValidationIssue(source=source, code=code)
        if issue not in issues:
            issues.append(issue)
    return problem_response(request, 422, errors=issues)


async def http_problem(request: Request, exc: Exception) -> Response:
    assert isinstance(exc, HTTPException)
    if not 400 <= exc.status_code <= 599:
        return Response(status_code=exc.status_code, headers=exc.headers)
    response = problem_response(request, exc.status_code)
    for name, value in (exc.headers or {}).items():
        if name.lower() in {"allow", "retry-after", "www-authenticate"}:
            response.headers[name] = value
    return response


def install_api_boundary(app: FastAPI) -> None:
    app.middleware("http")(correlate_request)
    app.add_exception_handler(RequestValidationError, validation_problem)
    app.add_exception_handler(HTTPException, http_problem)
    base_openapi = app.openapi

    def openapi() -> dict[str, Any]:
        schema = base_openapi()
        if "x-async-operation-contracts" in schema:
            return schema
        _, shared = models_json_schema(
            [
                (ProblemDetails, "serialization"),
                (PageQuery, "validation"),
                (PageInfo, "serialization"),
                (OperationAccepted, "serialization"),
                (OperationStatus, "serialization"),
            ],
            ref_template="#/components/schemas/{model}",
        )
        components = schema.setdefault("components", {})
        components.setdefault("schemas", {}).update(shared["$defs"])
        if "/api/v1/session" in schema["paths"]:
            components.setdefault("securitySchemes", {})[LOCAL_SESSION_SCHEME] = {
                "type": "apiKey",
                "in": "cookie",
                "name": SESSION_COOKIE_NAME,
                "description": "Existing first-party session. Local verification only.",
            }
        header = {
            "description": "Server-issued identifier for this request and its diagnostics.",
            "required": True,
            "schema": {"type": "string", "format": "uuid"},
        }
        for path in schema["paths"].values():
            for operation in path.values():
                responses = operation["responses"]
                validation = responses.get("422", {}).get("content", {})
                if validation.get("application/json", {}).get("schema") == {
                    "$ref": "#/components/schemas/HTTPValidationError"
                }:
                    responses["422"] = problem_responses([422])[422]
                responses.setdefault("500", problem_responses([500])[500])
                for response in responses.values():
                    response.setdefault("headers", {})[CORRELATION_HEADER] = header
        # Contract-only metadata. These operations are introduced by the owning M2/domain tasks.
        schema["x-async-operation-contracts"] = {
            "acceptance": {
                "status": 202,
                "schema": {"$ref": "#/components/schemas/OperationAccepted"},
                "idempotencyHeader": "Idempotency-Key",
                "errors": [401, 403, 409, 422],
                "condition": "The scoped operation record and durable task or outbox intent are committed.",
            },
            "polling": {
                "method": "GET",
                "path": "/api/v1/operations/{operation_id}",
                "status": 200,
                "schema": {"$ref": "#/components/schemas/OperationStatus"},
                "errors": [401, 404, 422],
                "condition": "Recheck current authority and resource scope on every read. A missing or out-of-scope operation returns 404.",
            },
            "cancellation": {
                "method": "POST",
                "path": "/api/v1/operations/{operation_id}/cancel",
                "status": 202,
                "schema": {"$ref": "#/components/schemas/OperationAccepted"},
                "errors": [401, 404, 409, 422],
                "idempotencyHeader": "Idempotency-Key",
                "condition": "Acknowledge only a committed, authorized cancellation request. A completed effect cannot be cancelled.",
            },
        }
        return schema

    app.openapi = openapi
