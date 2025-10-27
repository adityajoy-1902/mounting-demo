
from fastmcp import FastMCP

summarize_mcp = FastMCP("summarize-server")

@summarize_mcp.tool()
def summarize(text: str, max_sentences: int = 3) -> str:
    """
    Quick heuristic summarizer: splits into sentences and returns the first N.
    """
    if not text:
        return "Provide some text to summarize."
    sentences = [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]
    return ". ".join(sentences[:max_sentences]) + ("" if len(sentences) <= max_sentences else "...")

@summarize_mcp.tool(tags={"public"})
def keyword_extract(text: str, top_k: int = 5) -> list[str]:
    """
    Toy keyword extractor: returns top_k distinct words by frequency.
    """
    if not text:
        return []
    import re
    words = [w for w in re.findall(r"[a-zA-Z]+", text.lower()) if len(w) > 2]
    from collections import Counter
    return [w for w, _ in Counter(words).most_common(top_k)]
