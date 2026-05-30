"""
utils/formatter.py — Telegram-safe message formatting helpers
Keeps messages clean, truncated, and emoji-rich for mobile reading.
"""

MAX_LINE = 160  # Telegram renders cleanly up to ~160 chars per line


def truncate(text: str, max_len: int = MAX_LINE) -> str:
    """Trim text and add ellipsis if too long."""
    if not text:
        return ""
    text = text.strip()
    return text if len(text) <= max_len else text[:max_len - 1] + "…"


def article_line(article: dict, index: int = None) -> str:
    """Format a single article as a numbered Telegram line with link."""
    title = truncate(article.get("title", "No title"), 110)
    url = article.get("url", "")
    source = article.get("source", "")
    prefix = f"{index}. " if index else "• "
    source_tag = f" _{source}_" if source and source != "curated" else ""
    if url:
        return f"{prefix}[{title}]({url}){source_tag}"
    return f"{prefix}{title}{source_tag}"


def section(header: str, articles: list, max_items: int = 3) -> str:
    """Build a complete section block with header and article list."""
    if not articles:
        return f"{header}\n_No updates available right now._\n"
    lines = [header]
    for i, a in enumerate(articles[:max_items], start=1):
        lines.append(article_line(a, i))
    return "\n".join(lines)


def lifestyle_block(data: dict) -> str:
    """Format the global lifestyle spotlight section."""
    emoji = data.get("emoji", "🌍")
    headline = data.get("headline", "Global spotlight")
    points = data.get("points", [])
    lines = [f"*{emoji} Global Lifestyle Spotlight*", f"_{headline}_", ""]
    for p in points:
        lines.append(f"• {truncate(p, 140)}")
    return "\n".join(lines)


def morning_briefing(
    engineering: list,
    economy: list,
    agriculture: list,
    energy: list,
    global_tech: list,
    lifestyle: dict,
    username: str = "Engineer",
) -> str:
    """
    Assemble the full morning briefing message.
    Uses Telegram MarkdownV2-safe formatting (no special chars in link text).
    """
    import datetime
    today = datetime.date.today().strftime("%A, %d %B %Y")

    parts = [
        f"🌅 *Good morning, {username}\\!* — {today}",
        "_Your daily intelligence briefing_",
        "",
        section("🔧 *Mechanical Engineering*", engineering),
        "",
        section("🇳🇬 *Nigerian Economy & Business*", economy),
        "",
        section("🌱 *Agriculture & Agri\\-Tech*", agriculture),
        "",
        section("⚡ *African Energy Sector*", energy),
        "",
        section("🌍 *Global Engineering & Tech*", global_tech),
        "",
        lifestyle_block(lifestyle),
        "",
        "━━━━━━━━━━━━━━━━━━━━",
        "📌 Commands: /economy /engineering /energy /agriculture /lifestyle /cleanup",
        "_Stay sharp. Build the future._",
    ]
    return "\n".join(parts)


def escape_md(text: str) -> str:
    """Escape special MarkdownV2 characters for safe inline use."""
    special = r"_*[]()~`>#+-=|{}.!"
    for ch in special:
        text = text.replace(ch, f"\\{ch}")
    return text
