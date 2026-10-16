"""Layout and fidelity metrics (no LLM labels)."""

from typing import Tuple

import numpy as np
from sklearn.manifold import TSNE
from sklearn.metrics import pairwise_distances


def reduce_tsne(X, seed=42, perplexity=30.0):
    tsne = TSNE(n_components=2, perplexity=perplexity, random_state=seed, init="pca")
    return tsne.fit_transform(X)


def knn_preservation(X_high, X_low, k=10):
    from sklearn.neighbors import NearestNeighbors

    nh = NearestNeighbors(n_neighbors=k + 1).fit(X_high)
    nl = NearestNeighbors(n_neighbors=k + 1).fit(X_low)
    ih = nh.kneighbors(X_high, return_distance=False)[:, 1:]
    il = nl.kneighbors(X_low, return_distance=False)[:, 1:]
    score = 0.0
    for a, b in zip(ih, il):
        score += len(set(a) & set(b)) / k
    return score / len(X_high)


def trustworthiness(X_high, X_low, k=10):
    from sklearn.manifold import trustworthiness as sk_trust

    return float(sk_trust(X_high, X_low, n_neighbors=k))


def continuity(X_high, X_low, k=10):
    # approximate continuity via reversed trustworthiness
    return float(trustworthiness(X_low, X_high, k))
