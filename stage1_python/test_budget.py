import pytest
from ex11_custom_error import check_budget, BudgetError
def test_budget_pass():
    assert check_budget(3.5) =="预算检查通过。"  
    assert check_budget(0) =="预算检查通过。"
    assert check_budget(10.0) =="预算检查通过。" 

def test_budget_negative():
    with pytest.raises(ValueError):
        check_budget(-5)

def test_budget_exceeded():
    with pytest.raises(BudgetError):
        check_budget(10.1)
    with pytest.raises(BudgetError):
        check_budget(15)