def clean_text(text):
    return " ".join(text.split())
def is_sensitive(text):
    word = text.lower()
    if "password" in word or "api_key" in word or "sk-" in word:
        return True
    else:
        return False