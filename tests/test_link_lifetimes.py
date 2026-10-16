from hindsight.ingest.parse import Page, Revision, iter_pages
from hindsight.transform.link_lifetimes import build_lifetimes

FIX = __import__("os").path.join(__import__("os").path.dirname(__file__), "fixtures", "tiny_wiki.xml")


def test_build_lifetimes():
    pages = list(iter_pages(FIX))
    src_to_id = {p.title: p.page_id for p in pages}
    lt = build_lifetimes(pages, src_to_id, vandalism_window_days=0)
    # Alpha has Beta born 2020-01, still alive; Gamma born 2021, still alive
    alpha_lts = [l for l in lt if l.source_title == "Alpha"]
    assert len(alpha_lts) == 2
    targets = sorted(l.target_title for l in alpha_lts)
    assert targets == ["Beta", "Gamma"]
    for l in alpha_lts:
        assert l.died_at is None
