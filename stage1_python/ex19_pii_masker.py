import re
def mask_sensitive(text):
    text = re.sub(r"1\d{10}", "[PHONE]", text)
    text = re.sub(r"[\w.-]+@[\w.-]+\.\w+", "[EMAIL]", text)
    text = re.sub(r"sk-[\w.-]+", "[API_KEY]", text)
    return text

if __name__ == "__main__":
    sample = "联系手机 13812345678，邮箱 qweasdzxc@qq.com，密钥 sk-SDWASD.DWA"
    print(mask_sensitive(sample))