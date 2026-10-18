import os
import sys

from fastapi.testclient import TestClient

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from hindsight.serve.app import app


def test_health():
    c = TestClient(app)
    r = c.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
def test_article():
    c = TestClient(app)
    r = c.get("/article/1")
    assert r.status_code == 200
    assert r.json()["article_id"] == 1

