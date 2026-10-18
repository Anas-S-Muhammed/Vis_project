import pytest

torch = pytest.importorskip("torch")
import torch

from hindsight.models.gnn import GraphSAGE


def test_gnn():
    m=GraphSAGE(4,8)
    x=torch.randn(3,4); n=torch.randn(3,4)
    out=m(x,n)
    assert out.shape==(3,8)
from hindsight.layout.scoreboard import scoreboard


def test_scoreboard():
    preds=[{"src":1,"dst":2,"prob":0.9},{"src":1,"dst":3,"prob":0.2}]
    observed={(1,2)}
    s=scoreboard(preds,observed,0.5)
    assert s.confirmed==1 and s.missed==0
from hindsight.path import shortest_path


def test_path():
    adj={1:{2},2:{3},3:set()}
    assert shortest_path(adj,1,3)==[1,2,3]
