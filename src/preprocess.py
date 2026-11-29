import re

_URL = re.compile(r"https?://\S+|www\.\S+")
_MENTION = re.compile(r"[@#]\w+")

def clean_text(text: str) -> str:
    """Lowercase, strip URLs/mentions, keep letters, apostrophes and basic punctuation spacing."""
    text = str(text).lower()
    text = _URL.sub(" ", text)
    text = _MENTION.sub(" ", text)
    text = text.replace("n't", " not").replace("'m", " am")
    text = re.sub(r"[^a-z\s']", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def tokenize(text: str):
    return clean_text(text).split()
