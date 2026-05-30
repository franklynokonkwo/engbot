"""
ai/summarizer.py — AI-powered summarisation module
Currently a structured placeholder. Activate by setting ANTHROPIC_API_KEY in .env

Upgrade roadmap:
  Phase 1 (now):  Basic extractive summary (first N sentences)
  Phase 2:        Claude claude-sonnet-4-20250514 abstractive summary via Anthropic API
  Phase 3:        Personalised briefing based on user's reading history
  Phase 4:        Voice briefing via TTS + WhatsApp bridge
"""
import logging
import re
from config import ANTHROPIC_API_KEY

logger = logging.getLogger(__name__)


def summarise_text(text: str, max_sentences: int = 3) -> str:
    """
    Summarise `text`.
    - If ANTHROPIC_API_KEY is set → use Claude API (abstractive, high quality)
    - Otherwise → extractive fallback (first N sentences)
    """
    if ANTHROPIC_API_KEY:
        return _claude_summarise(text, max_sentences)
    return _extractive_summarise(text, max_sentences)


def _extractive_summarise(text: str, max_sentences: int = 3) -> str:
    """Simple extractive: return first N sentences."""
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return " ".join(sentences[:max_sentences])


def _claude_summarise(text: str, max_sentences: int = 3) -> str:
    """
    Call Anthropic Claude API for abstractive summarisation.
    Requires: pip install anthropic
    """
    try:
        import anthropic  # noqa: F401 — optional dependency
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": (
                        f"Summarise the following news text in exactly {max_sentences} "
                        f"concise sentences. Focus on facts. No preamble.\n\n{text}"
                    ),
                }
            ],
        )
        return message.content[0].text.strip()
    except ImportError:
        logger.warning("anthropic package not installed — falling back to extractive")
        return _extractive_summarise(text, max_sentences)
    except Exception as e:
        logger.error("Claude API error: %s", e)
        return _extractive_summarise(text, max_sentences)


def summarise_articles(articles: list) -> str:
    """
    Produce a one-paragraph briefing from a list of article dicts.
    Useful for sending ultra-compact updates.
    """
    if not articles:
        return "No recent articles to summarise."

    combined = " ".join(
        a.get("summary") or a.get("title", "") for a in articles[:5]
    )
    return summarise_text(combined, max_sentences=4)
