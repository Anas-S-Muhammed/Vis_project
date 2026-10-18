import numpy as np

from hindsight.layout.layout import knn_preservation, reduce_tsne, trustworthiness


def test_layout():
    rng=np.random.RandomState(0)
    X=rng.randn(40,8)
    Y=reduce_tsne(X, seed=1)
    assert Y.shape==(40,2)
    assert 0<=knn_preservation(X,Y,k=5)<=1
    assert 0<=trustworthiness(X,Y,k=5)<=1

