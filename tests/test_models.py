import pytest

torch = pytest.importorskip("torch")
from hindsight.models.calibration import TemperatureScaler
from hindsight.models.two_tower import TwoTower


def test_two_tower_shape():
    m=TwoTower(vocab=10,dim=4)
    s=torch.tensor([1,2]); t=torch.tensor([3,4])
    out=m(s,t)
    assert out.shape==(2,)

def test_calib():
    ts=TemperatureScaler()
    ts.fit([2.0,-2.0,1.0,-1.0],[1,0,1,0])
    p=ts.transform([2.0,-2.0])
    assert all(0<=x<=1 for x in p)
