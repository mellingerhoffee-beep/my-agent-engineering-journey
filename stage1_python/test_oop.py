import pytest
from ex21_wallet_oop import TokenWallet
def test_wallet_spend_success():
    wallet = TokenWallet("小明",10.0)    
    wallet.spend(3.5)       
    assert wallet.balance == pytest.approx(6.5)  
def test_wallet_negative_init():
    with pytest.raises(ValueError):
        TokenWallet("小明",-1)
def test_wallet_overspend():
    test_wallet = TokenWallet("小明",5.0) 
    with pytest.raises(ValueError): 
       test_wallet.spend(8.0) 
    

