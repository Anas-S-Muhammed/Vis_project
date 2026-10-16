"""Prediction ledger writer."""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from hindsight.contracts.models import PredictionRecord


def write_ledger(records: list[PredictionRecord], out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    path = out_dir / f"predictions_{stamp}.parquet"
    table = pa.Table.from_pylist([r.model_dump() for r in records])
    pq.write_table(table, path)
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    (out_dir / f"predictions_{stamp}.sha256").write_text(h)
    return path
