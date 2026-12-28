import pytest
from text_cleaner import clean_text,is_sensitive
def test_1():
    assert clean_text("hello  \n word") == "hello word"
    
def test_2():
    assert is_sensitive("sk-12345") is True
    assert is_sensitive("API_KEY=xxx") == True
def test_3():
    assert is_sensitive("你好，今天学pytest") ==False