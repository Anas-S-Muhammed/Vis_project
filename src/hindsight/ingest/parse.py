"""Streaming parse of MediaWiki XML dumps into link events."""

import re
import xml.etree.ElementTree as ET
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime

_NS = "{http://www.mediawiki.org/xml-export-0.11/}"
_LINK_RE = re.compile(r"\[\[([^\]|#]+)")


@dataclass
class Revision:
    rev_id: int
    timestamp: datetime
    text: str


@dataclass
class Page:
    page_id: int
    title: str
    namespace: int
    revisions: list[Revision] = field(default_factory=list)


def extract_links(text: str) -> list[str]:
    if not text:
        return []
    seen = set()
    out = []
    for m in _LINK_RE.finditer(text):
        t = m.group(1).strip()
        if t and t not in seen:
            seen.add(t)
            out.append(t)
    return out


def _parse_ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def iter_pages(path: str) -> Iterable[Page]:
    context = ET.iterparse(path, events=("end",))
    for event, elem in context:
        if elem.tag != f"{_NS}page":
            continue
        pid_el = elem.find(f"{_NS}id")
        title_el = elem.find(f"{_NS}title")
        ns_el = elem.find(f"{_NS}ns")
        page = Page(
            page_id=int(pid_el.text),
            title=title_el.text or "",
            namespace=int(ns_el.text) if ns_el is not None and ns_el.text else 0,
        )
        for rev_el in elem.findall(f"{_NS}revision"):
            rid = rev_el.find(f"{_NS}id")
            ts = rev_el.find(f"{_NS}timestamp")
            text_el = rev_el.find(f"{_NS}text")
            if rid is None or ts is None:
                continue
            page.revisions.append(
                Revision(
                    rev_id=int(rid.text),
                    timestamp=_parse_ts(ts.text),
                    text=text_el.text if text_el is not None and text_el.text else "",
                )
            )
        yield page
        elem.clear()
