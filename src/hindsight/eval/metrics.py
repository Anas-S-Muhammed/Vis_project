"""Metrics for link prediction."""

import numpy as np


def mrr(ranks: list[int]) -> float:
    if not ranks:
        return 0.0
    return float(np.mean([1.0 / r for r in ranks if r > 0]))


def hits_at(ranks, k):
    if not ranks:
        return 0.0
    return float(sum(1 for r in ranks if 0 < r <= k) / len(ranks))


def auc(scores_pos, scores_neg):
    sp = np.asarray(scores_pos, float)
    sn = np.asarray(scores_neg, float)
    if len(sp) == 0 or len(sn) == 0:
        return float("nan")
    cnt = 0
    tot = 0
    for a in sp:
        for b in sn:
            tot += 1
            if a > b:
                cnt += 1
            elif a == b:
                cnt += 0.5
    return cnt / tot


def average_precision(labels, scores):
    labels = np.asarray(labels, int)
    scores = np.asarray(scores, float)
    order = np.argsort(-scores)
    y = labels[order]
    tp = 0
    s = 0.0
    for i, yy in enumerate(y, 1):
        if yy == 1:
            tp += 1
            s += tp / i
    pos = int(labels.sum())
    return s / pos if pos else 0.0
