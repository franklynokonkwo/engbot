"""
config.py — Central configuration for EngBot
All secrets loaded from environment variables / .env file
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── Telegram ──────────────────────────────────────────────────────────────────
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "")          # Your personal chat ID

# ── News APIs ─────────────────────────────────────────────────────────────────
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")             # newsapi.org (free tier)
# Optional: add more API keys here as you upgrade
GNEWS_API_KEY = os.getenv("GNEWS_API_KEY", "")           # gnews.io (free tier)

# ── AI Upgrade Slot (future) ──────────────────────────────────────────────────
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")   # claude.ai API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# ── Scheduler ─────────────────────────────────────────────────────────────────
BRIEFING_HOUR = int(os.getenv("BRIEFING_HOUR", "7"))     # 7 AM daily briefing
BRIEFING_MINUTE = int(os.getenv("BRIEFING_MINUTE", "0"))
TIMEZONE = os.getenv("TIMEZONE", "Africa/Lagos")

# ── News fetch settings ───────────────────────────────────────────────────────
NEWS_CACHE_TTL = 3600          # seconds — avoid hammering APIs on every request
MAX_ARTICLES_PER_SECTION = 3  # keep briefings short and readable

# ── Lifestyle spotlight rotation ──────────────────────────────────────────────
LIFESTYLE_COUNTRIES = ["Brazil", "Thailand", "South Korea", "USA", "Australia"]
