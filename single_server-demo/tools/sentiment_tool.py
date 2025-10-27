# tools/sentiment_tool.py
from tools import my_server

@my_server.tool()
def analyze_sentiment(text: str) -> str:
    """Naive sentiment analyzer."""
    if not text:
        return "neutral"
    good = {"good","great","excellent","amazing","love","like","happy","joy","win","positive"}
    bad  = {"bad","terrible","awful","hate","dislike","sad","angry","lose","negative"}
    t = text.lower()
    score = sum(w in t for w in good) - sum(w in t for w in bad)
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"
