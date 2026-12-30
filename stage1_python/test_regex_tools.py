
from ex19_pii_masker import mask_sensitive
def test_mask_phone():
    assert mask_sensitive("联系电话 13812345678") == "联系电话 [PHONE]"
def test_mask_email_and_key():
    assert mask_sensitive("abc@gmail.com,sk-ws-123.abc") == "[EMAIL],[API_KEY]"
def test_normal_text_safe():
    assert mask_sensitive("你好，今天学习正则表达式") == "你好，今天学习正则表达式"


                          