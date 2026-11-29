"""Rule-based sentiment (lexicon + negation + intensifiers) and emotion detection."""
from collections import Counter
from .lexicons import POSITIVE, NEGATIVE, NEGATORS, INTENSIFIERS, EMOTIONS
from .preprocess import tokenize

def lexicon_score(text: str) -> float:
    """Return a score in [-1, 1]. Negators flip the next sentiment word; intensifiers scale it."""
    toks = tokenize(text)
    total, hits = 0.0, 0
    for i, w in enumerate(toks):
        base = 1.0 if w in POSITIVE else -1.0 if w in NEGATIVE else 0.0
        if base == 0.0:
            continue
        window = toks[max(0, i - 3):i]
        for prev in window:
            if prev in INTENSIFIERS:
                base *= INTENSIFIERS[prev]
        if any(p in NEGATORS for p in window):
            base *= -0.8
        total += base
        hits += 1
    if hits == 0:
        return 0.0
    return max(-1.0, min(1.0, total / (hits + 1)))  # +1 damps single-word swings

def lexicon_label(text: str, threshold: float = 0.15) -> str:
    s = lexicon_score(text)
    return "positive" if s > threshold else "negative" if s < -threshold else "neutral"

def detect_emotions(text: str) -> Counter:
    toks = set(tokenize(text))
    return Counter({emo: len(toks & words) for emo, words in EMOTIONS.items() if toks & words})

def dominant_emotion(text: str) -> str:
    c = detect_emotions(text)
    return c.most_common(1)[0][0] if c else "none"
