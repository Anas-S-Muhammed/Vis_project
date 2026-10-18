from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


class LinkEvent(_Base):
    schema_version: int = 1
    source_id: int
    target_id: int
    revision_id: int
    revision_timestamp: datetime
    present: bool


class LinkLifetime(_Base):
    schema_version: int = 1
    source_id: int
    target_id: int
    born_revision_id: int
    born_at: datetime
    died_revision_id: int | None = None
    died_at: datetime | None = None
    bot_revision: bool = False
    vandalism_filtered: bool = False


class Page(_Base):
    schema_version: int = 1
    page_id: int
    title: str
    namespace: int
    is_redirect: bool = False
    created_at: datetime | None = None

    @property
    def is_article(self) -> bool:
        return self.namespace == 0


class Redirect(_Base):
    schema_version: int = 1
    from_id: int
    to_id: int
    resolved_at: datetime


class Snapshot(_Base):
    schema_version: int = 1
    name: Literal["T0", "T1", "T2"]
    cut_date: datetime
    page_count: int
    link_count: int


class CandidatePair(_Base):
    schema_version: int = 1
    source_id: int
    target_id: int
    retrieval_score: float
    is_positive_known: bool = False


class EvidenceSnippet(_Base):
    schema_version: int = 1
    article_id: int
    revision_id: int
    sentence: str
    char_start: int
    char_end: int
    match_type: Literal["string", "embedding"]


class PredictionRecord(_Base):
    schema_version: int = 1
    source_id: int
    source_title: str
    target_id: int
    target_title: str
    raw_score: float
    calibrated_probability: float
    model_id: str
    snapshot_date: str
    evidence_refs: list[int] = Field(default_factory=list)


class MapPoint(_Base):
    schema_version: int = 1
    article_id: int
    title: str
    x: float
    y: float
    cluster_l0: int
    cluster_l1: int
    label_l0: str | None = None
    label_l1: str | None = None


class ClusterLabel(_Base):
    schema_version: int = 1
    cluster_id: int
    level: int
    central_title: str
    distinctive_terms: list[str] = Field(default_factory=list)
    size: int


class LayoutFidelityReport(_Base):
    schema_version: int = 1
    method: str
    trustworthiness: float
    continuity: float
    knn_preservation_k10: float
    knn_preservation_k50: float
    seed: int


class EvalReport(_Base):
    schema_version: int = 1
    metric: str
    value: float
    lower: float | None = None
    upper: float | None = None
    seeds: list[int] = Field(default_factory=list)
    negative_type: Literal["random", "degree", "embedding", "mixed"] = "mixed"
    stratum: str | None = None
    model_id: str | None = None


class SearchRequest(_Base):
    schema_version: int = 1
    query: str
    k: int = 20


class SearchResult(_Base):
    schema_version: int = 1
    article_id: int
    title: str
    score: float
    cluster_l0: int | None = None
    x: float | None = None
    y: float | None = None


class SearchResponse(_Base):
    schema_version: int = 1
    results: list[SearchResult]
    embedding_distance_note: str = (
        "Distances computed in original embedding space; 2D map is for navigation only."
    )


class ArticleDetail(_Base):
    schema_version: int = 1
    article_id: int
    title: str
    lead_text: str
    born_at: datetime | None = None
    attribution: str


class NeighborList(_Base):
    schema_version: int = 1
    article_id: int
    neighbors: list[tuple[int, float]]


class PredictionList(_Base):
    schema_version: int = 1
    article_id: int
    predictions: list[PredictionRecord]


class PathResponse(_Base):
    schema_version: int = 1
    source_id: int
    target_id: int
    hops: list[dict]


class LedgerStatus(_Base):
    schema_version: int = 1
    snapshot: str
    total_predictions: int
    confirmed: int
    missed: int
    pending: int


class HealthStatus(_Base):
    schema_version: int = 1
    status: str = "ok"
    artifact_manifest_hash: str | None = None
    version: str = "0.1.0"
