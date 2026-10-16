from hindsight.contracts.models import HealthStatus, LinkLifetime, PredictionRecord, Snapshot


def test_contracts_roundtrip():
    h = HealthStatus()
    assert h.status == "ok"
    s = Snapshot(name="T0", cut_date=__import__("datetime").datetime(2020, 1, 1, tzinfo=__import__("datetime").timezone.utc), page_count=3, link_count=2)
    assert s.name == "T0"
    lr = LinkLifetime(source_id=1, target_id=2, born_revision_id=101, born_at=s.cut_date)
    assert lr.died_at is None
    pr = PredictionRecord(source_id=1, source_title="Alpha", target_id=2, target_title="Beta", raw_score=0.5, calibrated_probability=0.4, model_id="baseline", snapshot_date="20200101")
    assert 0 <= pr.calibrated_probability <= 1
