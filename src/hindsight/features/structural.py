"""Structural link-prediction heuristics."""

from typing import Dict, Set


def common_neighbors(adj: Dict[int, Set[int]], u: int, v: int) -> int:
    return len(adj.get(u, set()) & adj.get(v, set()))


def jaccard(adj, u, v) -> float:
    nu, nv = adj.get(u, set()), adj.get(v, set())
    union = nu | nv
    if not union:
        return 0.0
    return len(nu & nv) / len(union)


def adamic_adar(adj, u, v) -> float:
    import math
    s = 0.0
    for w in adj.get(u, set()) & adj.get(v, set()):
        d = len(adj.get(w, ()))
        if d > 1:
            s += 1.0 / math.log(d)
    return s


def preferential_attachment(adj, u, v) -> int:
    return len(adj.get(u, ())) * len(adj.get(v, ()))


def resource_allocation(adj, u, v) -> float:
    s = 0.0
    for w in adj.get(u, set()) & adj.get(v, set()):
        d = len(adj.get(w, ()))
        if d:
            s += 1.0 / d
    return s
