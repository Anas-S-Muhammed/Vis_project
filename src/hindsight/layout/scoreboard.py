"""Hindsight scoreboard helpers."""

from dataclasses import dataclass


@dataclass
class Scoreboard:
    total: int
    confirmed: int
    missed: int
    precision: float


def scoreboard(predictions, observed, threshold=0.5):
    kept = [p for p in predictions if p["prob"] >= threshold]
    conf = sum(1 for p in kept if (p["src"], p["dst"]) in observed)
    miss = len(kept) - conf
    prec = conf / len(kept) if kept else 0.0
    return Scoreboard(total=len(kept), confirmed=conf, missed=miss, precision=prec)
EOF
cat > src/hindsight/path.py << 'EOF'
"""Simple BFS path over adjacency."""

from collections import deque


def shortest_path(adj, src, dst):
    if src == dst:
        return [src]
    q = deque([(src, [src])])
    seen = {src}
    while q:
        u, path = q.popleft()
        for v in adj.get(u, ()):
            if v in seen:
                continue
            if v == dst:
                return path + [v]
            seen.add(v)
            q.append((v, path + [v]))
    return []
EOF
echo done