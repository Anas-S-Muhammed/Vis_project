"""Bronze stage: per-revision link events.

Streams a MediaWiki XML dump and writes Parquet of raw link events.
The bronze schema is internal to Layer 1 (bronze -> silver); the cross-layer
contract (src/hindsight/contracts/models.py) begins at silver, where every
target has been resolved to a numeric page id.

Schema (explicit, committed here):
  source_id          int64   Wikipedia page id of the source article
  target_title       string  unresolved link target as it appears in wikitext
  revision_id        int64   revision id in which this event was observed
  revision_timestamp timestamp(us, UTC)  revision timestamp
  present            bool    True = link appears in this revision's wikitext;
                               False = link was present before and is now gone

Idempotent: re-running overwrites the bronze directory with identical output.
"""

from __future__ import annotations

import os
import sys
from collections.abc import Iterable, Iterator
from pathlib import Path

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "src")))

import pyarrow as pa
import pyarrow.parquet as pq

from hindsight.ingest.parse import Page, extract_links, iter_pages

BRONZE_SCHEMA = pa.schema(
    [
        pa.field("source_id", pa.int64()),
        pa.field("target_title", pa.string()),
        pa.field("revision_id", pa.int64()),
        pa.field("revision_timestamp", pa.timestamp("us", tz="UTC")),
        pa.field("present", pa.bool_()),
    ]
)


def iter_link_events(pages: Iterable[Page]) -> Iterator[dict]:
    """Yield one event dict per (revision, link) presence toggle.

    A link that appears for the first time yields present=True; a link that
    was present and is absent in this revision yields present=False. This is
    the raw event stream from which link lifetimes are derived.
    """
    for page in pages:
        if page.namespace != 0:
            continue
        # Link state belongs to one source article. Sharing it across pages
        # creates false removals when a target is absent from the next page.
        present: set[str] = set()
        for rev in sorted(page.revisions, key=lambda r: r.timestamp):
            links = set(extract_links(rev.text))
            for t in links:
                if t not in present:
                    present.add(t)
                    yield {
                        "source_id": page.page_id,
                        "target_title": t,
                        "revision_id": rev.rev_id,
                        "revision_timestamp": rev.timestamp,
                        "present": True,
                    }
            for t in list(present):
                if t not in links:
                    present.discard(t)
                    yield {
                        "source_id": page.page_id,
                        "target_title": t,
                        "revision_id": rev.rev_id,
                        "revision_timestamp": rev.timestamp,
                        "present": False,
                    }


def build_bronze(dump_path: str | Path, out_dir: str | Path, workers: int = 1) -> Path:
    """Parse a dump into bronze link-event Parquet. Returns the output directory."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    # Stream bounded batches; Wikipedia dumps are too large to materialize in
    # memory. `workers` remains accepted for config compatibility; parsing is
    # currently sequential so the output stays deterministic and bounded.
    del workers
    partitioned_dir = out_dir / "partitioned"
    partitioned_dir.mkdir(exist_ok=True)
    for old_partition in partitioned_dir.glob("year=*.parquet"):
        old_partition.unlink()

    batch: list[dict] = []
    partition_writers: dict[int, pq.ParquetWriter] = {}
    main_writer = pq.ParquetWriter(out_dir / "link_events.parquet", BRONZE_SCHEMA)

    def flush(rows: list[dict]) -> None:
        if not rows:
            return
        table = pa.Table.from_pylist(rows, schema=BRONZE_SCHEMA)
        main_writer.write_table(table)
        by_year: dict[int, list[dict]] = {}
        for row in rows:
            by_year.setdefault(row["revision_timestamp"].year, []).append(row)
        for year, year_rows in by_year.items():
            writer = partition_writers.get(year)
            if writer is None:
                writer = pq.ParquetWriter(partitioned_dir / f"year={year}.parquet", BRONZE_SCHEMA)
                partition_writers[year] = writer
            writer.write_table(pa.Table.from_pylist(year_rows, schema=BRONZE_SCHEMA))

    for event in iter_link_events(iter_pages(str(dump_path))):
        batch.append(event)
        if len(batch) >= 10_000:
            flush(batch)
            batch.clear()
    flush(batch)
    main_writer.close()
    for writer in partition_writers.values():
        writer.close()

    # Keep the partition directory ready for downstream year filtering.
    return out_dir


def load_bronze_events(out_dir: str | Path) -> list[dict]:
    """Load bronze events as plain dicts (small-scale helper for tests/pipeline)."""
    return pq.read_table(Path(out_dir) / "link_events.parquet").to_pylist()


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1)
    args = ap.parse_args()
    build_bronze(args.dump, args.out, workers=args.workers)
