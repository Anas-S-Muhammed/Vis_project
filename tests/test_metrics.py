from hindsight.eval.metrics import auc, hits_at, mrr


def test_mrr():
    assert abs(mrr([1,2,4]) - (1+0.5+0.25)/3) < 1e-9
def test_hits():
    assert hits_at([1,2,10],5)==2/3
def test_auc():
    assert auc([0.9,0.8],[0.1,0.2])==1.0

