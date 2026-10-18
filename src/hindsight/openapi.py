"""
OpenAPI export (simple stub for server metadata).
"""
import json
from pathlib import Path


def export_openapi(app, path: str = "docs/openapi.json"):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(app.openapi(), indent=2), encoding="utf-8")
    return p
