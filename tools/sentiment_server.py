# tools/sentiment_server.py
from fastmcp import FastMCP

sentiment_mcp = FastMCP("sentiment-server")

@sentiment_mcp.tool()
def analyze_sentiment(text: str) -> str:
    """
    Naive sentiment: counts good/bad words to label positive/negative/neutral.
    """
    if not text:
        return "neutral"

    good = {"good","great","excellent","amazing","love","like","happy","joy","win","positive"}
    bad  = {"bad","terrible","awful","hate","dislike","sad","angry","lose","negative"}

    t = text.lower()
    score = sum(w in t for w in good) - sum(w in t for w in bad)
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"



def summarize(text: str, max_sentences: int = 3) -> str:
    """
    Quick heuristic summarizer: splits into sentences and returns the first N.
    """
    if not text:
        return "Provide some text to summarize."
    sentences = [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]
    return ". ".join(sentences[:max_sentences]) + ("" if len(sentences) <= max_sentences else "...")
