import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from hindsight.contracts.models import PredictionRecord
from hindsight.ledger import write_ledger


def test_ledger(tmp_path):
    recs = [
        PredictionRecord(
            source_id=1,
            source_title="A",
            target_id=2,
            target_title="B",
            raw_score=0.5,
            calibrated_probability=0.4,
            model_id="m",
            snapshot_date="20200101",
        )
    ]
    p = write_ledger(recs, tmp_path)
    assert p.exists()
    assert (tmp_path / (p.stem + ".sha256")).exists()
    assert (tmp_path / "manifest.json").exists()


def test_ledger_rejects_empty(tmp_path):
    try:
        write_ledger([], tmp_path)
        raise AssertionError("Expected ValueError for empty ledger")
    except ValueError:
        pass
