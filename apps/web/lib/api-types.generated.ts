// Generated from FastAPI OpenAPI by app.api.export_types. Do not edit.
// OpenAPI SHA-256: 15a025fddc00951526c61897c5584030585cabb33540166597ae71a30e5ba2de

export type HealthStatus = {
  "status": "live" | "ready";
};

export type OperationAccepted = {
  "operation_id": string;
  "status_url": string;
};

export type OperationStatus = {
  "operation_id": string;
  "state": "queued" | "running" | "waiting" | "succeeded" | "failed" | "cancelled";
  "cancellation_requested": boolean;
  "reason_code"?: "reconciliation_required" | null;
};

export type PageInfo = {
  "next_cursor": string | null;
};

export type PageQuery = {
  "limit"?: number;
  "cursor"?: string | null;
};

export type ProblemDetails = {
  "type": "about:blank";
  "title": string;
  "status": number;
  "detail": string;
  "correlation_id": string;
  "errors"?: Array<ValidationIssue> | null;
};

export type SessionIdentity = {
  "accountId": string;
};

export type ValidationIssue = {
  "source": "path" | "query" | "header" | "cookie" | "body" | "request";
  "code": "required" | "invalid" | "out_of_bounds" | "unknown_field";
};
