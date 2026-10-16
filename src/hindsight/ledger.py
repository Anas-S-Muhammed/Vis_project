"""Prediction ledger writer."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from hindsight.contracts.models import PredictionRecord


def write_ledger(records: list[PredictionRecord], out_dir: Path) -> Path:
    if not isinstance(records, list) or not records:
        raise ValueError("records must be a non-empty list of PredictionRecord instances")

    validated: list[PredictionRecord] = []
    for record in records:
        if isinstance(record, dict):
            validated.append(PredictionRecord.model_validate(record))
        elif isinstance(record, PredictionRecord):
            validated.append(record)
        else:
            raise TypeError("Each ledger entry must be a PredictionRecord or dict")

    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    path = out_dir / f"predictions_{stamp}.parquet"
    table = pa.Table.from_pylist([r.model_dump() for r in validated])
    pq.write_table(table, path)

    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    (out_dir / f"predictions_{stamp}.sha256").write_text(digest)

    manifest = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "file": path.name,
        "records": len(validated),
        "sha256": digest,
        "model_ids": sorted({r.model_id for r in validated}),
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return path
