import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# =====================
# CONFIG
# =====================
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# =====================
# COMMANDS
# =====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 EngBot Active\n\nSend 'hi' for daily engineering intelligence."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/engineering - trends\n"
        "/economy - Nigeria business\n"
        "/energy - energy sector\n"
        "/agriculture - agri-tech\n"
        "/lifestyle - global lifestyle"
    )


async def engineering(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔧 Mechanical Engineering Trend:\n"
        "- AI in manufacturing is growing\n"
        "- Smart materials research increasing\n"
        "- Robotics automation expanding globally"
    )


async def economy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Nigeria Economy Insight:\n"
        "- Fintech still leading growth\n"
        "- Agriculture investment rising\n"
        "- Energy sector attracting foreign interest"
    )


async def energy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ Energy Update:\n"
        "- Solar adoption increasing in Africa\n"
        "- Oil & gas still dominant but shifting\n"
        "- Grid modernization projects ongoing"
    )


async def agriculture(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 Agri-Tech Update:\n"
        "- Smart farming sensors rising\n"
        "- Drone farming expanding\n"
        "- Nigeria food production tech improving"
    )


async def lifestyle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌍 Global Lifestyle:\n"
        "- Korea: tech-driven student culture\n"
        "- USA: startup ecosystem strong\n"
        "- Brazil: industrial + energy growth\n"
        "- Thailand: tourism + tech blend"
    )


# =====================
# MESSAGE HANDLER
# =====================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "hi":
        await update.message.reply_text(
            "👋 Good morning\n"
            "🔧 Engineering world is evolving fast today\n"
            "Type /engineering for updates"
        )
    else:
        await update.message.reply_text(
            "I understand commands like /help or say 'hi'"
        )


# =====================
# MAIN
# =====================
def main():
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN not set in environment variables")

    app = Application.builder().token(TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("engineering", engineering))
    app.add_handler(CommandHandler("economy", economy))
    app.add_handler(CommandHandler("energy", energy))
    app.add_handler(CommandHandler("agriculture", agriculture))
    app.add_handler(CommandHandler("lifestyle", lifestyle))

    # Messages
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()