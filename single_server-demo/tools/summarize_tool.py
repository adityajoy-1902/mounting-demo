# tools/summarize_tool.py
from tools import my_server

@my_server.tool()
def summarize(text: str, max_sentences: int = 3) -> str:
    """Quick heuristic summarizer."""
    if not text:
        return "Provide some text to summarize."
    sentences = [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]
    return ". ".join(sentences[:max_sentences]) + ("" if len(sentences) <= max_sentences else "...")
