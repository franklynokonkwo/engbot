"""
handlers/commands.py — All slash command handlers
Each command fetches fresh (or cached) data and replies with a formatted section.
"""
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
    LIFESTYLE_DATA,
)
from utils.formatter import section, lifestyle_block


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name = update.effective_user.first_name or "Engineer"
    msg = (
        f"👋 *Welcome, {name}\\!*\n\n"
        "I'm your *EngBot* — a daily intelligence assistant for mechanical engineering "
        "students in Nigeria\\.\n\n"
        "*What I cover:*\n"
        "🔧 Mechanical engineering innovation\n"
        "🇳🇬 Nigerian business & economy\n"
        "🌱 Agriculture & agri\\-tech \\(Nigeria/Africa\\)\n"
        "⚡ African energy sector\n"
        "🌍 Global tech breakthroughs\n"
        "🌎 Global lifestyle spotlights\n\n"
        "*Commands:*\n"
        "/economy — Nigerian & global economy\n"
        "/engineering — Engineering news & breakthroughs\n"
        "/energy — African energy sector\n"
        "/agriculture — Agri\\-tech & food security\n"
        "/lifestyle — Global engineering lifestyle\n"
        "/cleanup — Telegram noise reduction tips\n"
        "/help — Show this menu\n\n"
        "Or just say *hi* for your full morning briefing\\! 🌅"
    )
    await update.message.reply_text(msg, parse_mode=ParseMode.MARKDOWN_V2)


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await cmd_start(update, context)


async def cmd_engineering(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("⏳ Fetching engineering news…")
    articles = fetch_engineering()
    text = (
        "🔧 *Engineering & Innovation*\n\n"
        + section("", articles, max_items=5)
        + "\n\n_Tap any headline to read the full article\\._"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)


async def cmd_economy(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("⏳ Fetching economy & business news…")
    articles = fetch_economy()
    text = (
        "🇳🇬 *Nigerian Economy & Business Intelligence*\n\n"
        + section("", articles, max_items=5)
        + "\n\n_Sources: BusinessDay, Nairametrics, TechCabal_"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)


async def cmd_energy(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("⏳ Fetching energy sector news…")
    articles = fetch_energy()
    text = (
        "⚡ *African Energy Sector*\n\n"
        + section("", articles, max_items=5)
        + "\n\n_Covers: Solar, Oil & Gas, Renewables, Grid_"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)


async def cmd_agriculture(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("⏳ Fetching agriculture & agri-tech news…")
    articles = fetch_agriculture()
    text = (
        "🌱 *Agriculture & Agri\\-Tech \\(Nigeria/Africa\\)*\n\n"
        + section("", articles, max_items=5)
        + "\n\n_Covers: Smart farming, cold chain, agri\\-finance_"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)


async def cmd_nigeria(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Combined Nigeria snapshot: economy + agriculture + energy."""
    await update.message.reply_text("⏳ Building your Nigeria snapshot…")
    econ = fetch_economy()[:2]
    agri = fetch_agriculture()[:2]
    energy = fetch_energy()[:1]
    combined = econ + agri + energy
    text = (
        "🇳🇬 *Nigeria Snapshot*\n\n"
        + section("💼 _Economy_", econ[:2])
        + "\n\n"
        + section("🌱 _Agriculture_", agri[:2])
        + "\n\n"
        + section("⚡ _Energy_", energy[:1])
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)


async def cmd_lifestyle(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Show global lifestyle spotlight.
    Usage: /lifestyle  (auto-rotates daily)
           /lifestyle brazil  (specific country)
    """
    args = context.args
    country = None
    if args:
        arg = args[0].strip().title()
        # Map common aliases
        alias = {"Korea": "South Korea", "Kr": "South Korea", "Th": "Thailand",
                 "Br": "Brazil", "Au": "Australia", "Us": "USA"}
        country = alias.get(arg, arg)
        if country not in LIFESTYLE_DATA:
            country = None

    data = fetch_lifestyle(country)
    text = lifestyle_block(data) + (
        "\n\n_Use /lifestyle brazil, /lifestyle korea, etc\\. to choose a country\\._"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2)


async def cmd_cleanup(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Telegram noise-reduction guide."""
    text = (
        "🧹 *Telegram Clean\\-Up Guide*\n\n"
        "*Mute noisy groups without leaving:*\n"
        "• Long\\-press group → Mute → Select duration\n"
        "• Or: Group info → Notifications → Mute\n\n"
        "*Archive inactive chats:*\n"
        "• Swipe left on a chat → Archive\n"
        "• Archived chats won't show notifications\n\n"
        "*Leave low\\-value channels:*\n"
        "• Ask yourself: *Did this add value in the last 7 days?*\n"
        "• If no → Long\\-press → Leave\n\n"
        "*Focus Mode \\(manual\\):*\n"
        "• Create a folder called 🎯 _Priority_ with your 5 most important contacts\n"
        "• Settings → Chat Folders → Add Folder\n"
        "• Start your Telegram day inside the Priority folder only\n\n"
        "*Suggested keeps for an engineering student:*\n"
        "✅ TechCabal, Engineering.com, ASME, Nairametrics\n"
        "❌ Mute: News channels that post 20\\+ times/day\n"
        "❌ Leave: Promo/discount groups, inactive project chats\n\n"
        "🤖 _Future upgrade: I'll scan your groups and auto\\-rank by value_"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2)


async def cmd_global(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("⏳ Fetching global tech news…")
    articles = fetch_global_tech()
    text = (
        "🌍 *Global Engineering & Technology*\n\n"
        + section("", articles, max_items=5)
        + "\n\n_Sources: IEEE, MIT News, Nature Engineering_"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN_V2,
                                    disable_web_page_preview=True)
