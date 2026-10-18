import os

from hindsight.ingest.parse import extract_links, iter_pages

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "tiny_wiki.xml")

def test_extract_links():
    assert extract_links("x [[Beta]] y [[Gamma]] [[Beta]]") == ["Beta", "Gamma"]

def test_iter_pages():
    pages = list(iter_pages(FIX))
    assert len(pages) == 3
    titles = [p.title for p in pages]
    assert titles == ["Alpha", "Beta", "Gamma"]
    alpha = pages[0]
    assert len(alpha.revisions) == 2
    assert extract_links(alpha.revisions[1].text) == ["Beta", "Gamma"]

