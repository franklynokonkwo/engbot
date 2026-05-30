"""
handlers/messages.py — Natural language message handler
Responds to greetings, summarise requests, and unknown messages.
"""
import re
from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from fetchers.news import (
    fetch_engineering,
    fetch_economy,
    fetch_agriculture,
    fetch_energy,
    fetch_global_tech,
    fetch_lifestyle,
)
from utils.formatter import morning_briefing

# Greeting patterns
GREET_RE = re.compile(
    r"\b(hi|hello|hey|good\s*morning|good\s*day|morning|sup|yo|hy|hii|helo)\b",
    re.IGNORECASE,
)

SUMMARISE_RE = re.compile(
    r"\b(summar(ise|ize)|tldr|tl;dr|brief|shorten)\b", re.IGNORECASE
)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg_text = update.message.text or ""
    user = update.effective_user
    name = user.first_name if user else "Engineer"

    # ── Greeting → morning briefing ──────────────────────────────────────────
    if GREET_RE.search(msg_text):
        await update.message.reply_text(
            "🔄 Building your morning briefing… give me a moment."
        )
        try:
            briefing = morning_briefing(
                engineering=fetch_engineering(),
                economy=fetch_economy(),
                agriculture=fetch_agriculture(),
                energy=fetch_energy(),
                global_tech=fetch_global_tech(),
                lifestyle=fetch_lifestyle(),
                username=name,
            )
            await update.message.reply_text(
                briefing,
                parse_mode=ParseMode.MARKDOWN_V2,
                disable_web_page_preview=True,
            )
        except Exception as e:
            await update.message.reply_text(
                f"⚠️ Couldn't build briefing right now: {e}\n\nTry /engineering or /economy directly."
            )
        return

    # ── Summarise request ────────────────────────────────────────────────────
    if SUMMARISE_RE.search(msg_text):
        # Strip the command word and summarise what's left
        content = SUMMARISE_RE.sub("", msg_text).strip()
        if len(content) < 30:
            await update.message.reply_text(
                "✏️ *How to use summarise mode:*\n\n"
                "Paste any long text and I'll condense it\\.\n"
                "Example: `summarise [paste text here]`\n\n"
                "🤖 _Full AI summarisation coming soon — will use Claude API_",
                parse_mode=ParseMode.MARKDOWN_V2,
            )
        else:
            # Basic extractive summary: first 3 sentences
            sentences = re.split(r"(?<=[.!?])\s+", content)
            summary = " ".join(sentences[:3])
            await update.message.reply_text(
                f"📝 *Summary:*\n\n{summary}\n\n"
                "_\\(Full AI\\-powered summarisation coming in the next upgrade\\)_",
                parse_mode=ParseMode.MARKDOWN_V2,
            )
        return

    # ── Contextual keyword matching ──────────────────────────────────────────
    lower = msg_text.lower()

    if any(kw in lower for kw in ["engineer", "mechanical", "robot", "cad", "design", "materials"]):
        await update.message.reply_text(
            "🔧 Sounds like you want engineering updates\\! Try /engineering",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    if any(kw in lower for kw in ["economy", "business", "naira", "cbn", "invest", "startup", "money"]):
        await update.message.reply_text(
            "💼 Sounds like you want business intel\\! Try /economy or /nigeria",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    if any(kw in lower for kw in ["energy", "solar", "power", "electricity", "oil", "gas"]):
        await update.message.reply_text(
            "⚡ Energy sector updates here\\! Try /energy",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    if any(kw in lower for kw in ["farm", "agri", "food", "crop", "harvest"]):
        await update.message.reply_text(
            "🌱 Agriculture updates coming up\\! Try /agriculture",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    if any(kw in lower for kw in ["lifestyle", "brazil", "korea", "australia", "usa", "thailand", "abroad", "abroad"]):
        await update.message.reply_text(
            "🌍 Global lifestyle spotlight\\! Try /lifestyle or /lifestyle korea",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    # ── Default fallback ─────────────────────────────────────────────────────
    await update.message.reply_text(
        "👋 Not sure what you mean\\. Say *hi* for your morning briefing, or use:\n"
        "/engineering · /economy · /energy · /agriculture · /lifestyle · /cleanup",
        parse_mode=ParseMode.MARKDOWN_V2,
    )
