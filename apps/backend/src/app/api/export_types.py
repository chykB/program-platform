"""Generate frontend types from the local FastAPI OpenAPI document."""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from app.main import create_app
from app.platform.settings import Settings

OUTPUT = Path(__file__).resolve().parents[4] / "web" / "lib" / "api-types.generated.ts"
SCHEMA_REF = "#/components/schemas/"
PRIMITIVES = {
    "string": "string",
    "integer": "number",
    "number": "number",
    "boolean": "boolean",
    "null": "null",
}


def typescript(schema: dict[str, Any]) -> str:
    """Project the JSON schema forms used by the shared contract models."""
    if "$ref" in schema:
        target = schema["$ref"]
        if not target.startswith(SCHEMA_REF):
            raise ValueError(f"Unsupported schema reference: {target}")
        return target.removeprefix(SCHEMA_REF)
    if "const" in schema:
        return json.dumps(schema["const"])
    if "enum" in schema:
        return " | ".join(json.dumps(value) for value in schema["enum"])
    if "anyOf" in schema:
        return " | ".join(typescript(option) for option in schema["anyOf"])
    kind = schema.get("type")
    if kind in PRIMITIVES:
        return PRIMITIVES[kind]
    if kind == "array":
        return f"Array<{typescript(schema['items'])}>"
    if kind == "object" and "properties" in schema:
        required = set(schema.get("required", []))
        lines: list[str] = []
        for name, definition in schema["properties"].items():
            optional = "" if name in required else "?"
            lines.append(f"  {json.dumps(name)}{optional}: {typescript(definition)};")
        return "{\n" + "\n".join(lines) + "\n}"
    raise ValueError(f"Unsupported OpenAPI schema form: {schema}")


def render() -> str:
    # This engine is never connected. Explicit settings make export independent of local secrets.
    settings = Settings.model_validate(
        {
            "environment": "test",
            "database_url": "postgresql+psycopg://schema_export@127.0.0.1:1/schema_export",
            "web_origin": "https://127.0.0.1:3000",
            "auth_service_secret": "0" * 64,
        }
    )
    app = create_app(settings)
    try:
        schema = app.openapi()
    finally:
        app.state.database_engine.dispose()
    digest = hashlib.sha256(json.dumps(schema, sort_keys=True).encode()).hexdigest()
    sections = [
        "// Generated from FastAPI OpenAPI by app.api.export_types. Do not edit.",
        f"// OpenAPI SHA-256: {digest}",
    ]
    for name, definition in sorted(schema["components"]["schemas"].items()):
        sections.append(f"\nexport type {name} = {typescript(definition)};")
    return "\n".join(sections) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Check for contract drift."
    )
    args = parser.parse_args()
    expected = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != expected.encode():
            raise SystemExit(
                "Frontend API types are stale. Regenerate with app.api.export_types."
            )
        print("Frontend API types match FastAPI OpenAPI.")
    else:
        OUTPUT.write_bytes(expected.encode())


if __name__ == "__main__":
    main()
