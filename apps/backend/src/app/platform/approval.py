"""Canonical fingerprints for internal, action-specific approvals."""

from collections.abc import Mapping
from hashlib import sha256
from json import dumps


def approval_fingerprint(payload: Mapping[str, object]) -> str:
    canonical_payload = dumps(dict(payload), sort_keys=True, separators=(",", ":"))
    return sha256(canonical_payload.encode("utf-8")).hexdigest()
