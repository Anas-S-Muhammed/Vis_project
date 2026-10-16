from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

from hindsight.ingest.parse import Page, Revision, extract_links


@dataclass
class Lifetime:
    source_id: int
    source_title: str
    target_title: str
    born_revision_id: int
    born_at: datetime
    died_revision_id: int | None = None
    died_at: datetime | None = None


def build_lifetimes(pages: List[Page], source_to_id: Dict[str, int],
                    vandalism_window_days: int = 3) -> List[Lifetime]:
    titles = {p.title: p for p in pages}
    # map title->page id via provided
    result: List[Lifetime] = []
    for src in pages:
        if src.namespace != 0:
            continue
        src_id = source_to_id.get(src.title)
        if src_id is None:
            continue
        # reconstruct per-link presence across revisions
        # current present set
        present: Dict[str, Tuple[int, datetime]] = {}  # target -> (rev_id, ts)
        revisions = sorted(src.revisions, key=lambda r: r.timestamp)
        # track last seen presence for died detection
        # We'll process revision by revision
        for rev in revisions:
            links = set(extract_links(rev.text))
            # born: new links
            for t in links:
                if t not in present:
                    present[t] = (rev.rev_id, rev.timestamp)
            # died: links in present but not in this revision
            to_die = [t for t in list(present.keys()) if t not in links]
            for t in to_die:
                born_rid, born_ts = present.pop(t)
                # vandalism filter: vanish within short window
                if (rev.timestamp - born_ts).days < vandalism_window_days:
                    continue
                tid = source_to_id.get(t)
                result.append(Lifetime(
                    source_id=src_id,
                    source_title=src.title,
                    target_title=t,
                    born_revision_id=born_rid,
                    born_at=born_ts,
                    died_revision_id=rev.rev_id,
                    died_at=rev.timestamp,
                ))
        # remaining present -> still alive
        for t, (born_rid, born_ts) in present.items():
            result.append(Lifetime(
                source_id=src_id,
                source_title=src.title,
                target_title=t,
                born_revision_id=born_rid,
                born_at=born_ts,
            ))
    return result
