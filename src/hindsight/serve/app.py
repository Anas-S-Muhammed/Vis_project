"""FastAPI serving layer (fixture-backed)."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "src")))

from fastapi import FastAPI

from hindsight.contracts.models import ArticleDetail, HealthStatus, PredictionList

app = FastAPI(title="HINDSIGHT API")


@app.middleware("http")
async def strip_api_prefix(request, call_next):
    """Allow the same /api/* URL to work through Vercel and local nginx."""
    path = request.scope["path"]
    if path.startswith("/api/"):
        request.scope["path"] = path[4:]
    return await call_next(request)


@app.get("/health")
def health() -> dict:
    return HealthStatus().model_dump()


@app.get("/article/{article_id}")
def article(article_id: int) -> dict:
    payload = ArticleDetail(
        article_id=article_id,
        title=f"article-{article_id}",
        lead_text="",
        attribution="Wikipedia, CC BY-SA",
    )
    return payload.model_dump()


@app.get("/predictions/{article_id}")
def predictions(article_id: int) -> dict:
    payload = PredictionList(article_id=article_id, predictions=[])
    return payload.model_dump()


@app.get("/scoreboard")
def scoreboard() -> dict:
    from hindsight.layout.scoreboard import Scoreboard

    payload = Scoreboard(total=0, confirmed=0, missed=0, precision=0.0)
    return payload.__dict__
