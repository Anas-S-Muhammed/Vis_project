"""
OpenAPI export (simple stub for server metadata).
"""
from pathlib import Path


def export_openapi(app, path: str = "docs/openapi.json"):
    p = Path(path)
    p.parent.mkdir(exist_ok=True)
    try:
        p.write_text(app.openapi_json(indent=2))
    except Exception as e:
        p.write_text('{"error": "%s"}' % e)
    return p
EOF
echo ok