// Generated from FastAPI OpenAPI by app.api.export_types. Do not edit.
// OpenAPI SHA-256: d74c4d0b6031c74aeaf46009148edf61bc6c57a176e758249a8af956d9480c41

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

export type WorkspaceAccess = {
  "staffSecurity": boolean;
};
