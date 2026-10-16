"""FastAPI serving layer (fixture-backed)."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "src")))

from fastapi import FastAPI

from hindsight.contracts.models import HealthStatus

app = FastAPI(title="HINDSIGHT API")


@app.get("/health")
def health() -> dict:
    return HealthStatus().model_dump()


@app.get("/article/{article_id}")
def article(article_id: int) -> dict:
    return {
        "schema_version": 1,
        "article_id": article_id,
        "title": f"article-{article_id}",
        "lead_text": "",
        "attribution": "Wikipedia, CC BY-SA",
    }


@app.get("/predictions/{article_id}")
def predictions(article_id: int) -> dict:
    return {"article_id": article_id, "predictions": []}

@app.get('/scoreboard')
def scoreboard():
    from hindsight.layout.scoreboard import Scoreboard
    return Scoreboard(total=0,confirmed=0,missed=0,precision=0.0).__dict__
