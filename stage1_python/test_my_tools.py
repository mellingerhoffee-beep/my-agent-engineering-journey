import pytest
from my_tools import calc_cost,get_local_time
def test_calc_cost_normal():
    assert calc_cost(5000,1000) == pytest.approx(0.018)
    assert calc_cost(1000000,0) == pytest.approx(2.0)
def test_calc_cost_zero():
    assert calc_cost(0,0) == pytest.approx(0)
def test_get_local_time_format():
    now = get_local_time()
    assert len(now) == 19
    assert "-" in now
    assert ":" in now
