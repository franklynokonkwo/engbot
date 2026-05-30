import asyncio
import logging
import sys

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
)

from config import TELEGRAM_BOT_TOKEN
from handlers.commands import (
    cmd_start, cmd_help, cmd_engineering, cmd_economy,
    cmd_energy, cmd_agriculture, cmd_nigeria,
    cmd_lifestyle, cmd_cleanup, cmd_global,
)
from handlers.messages import handle_text
from scheduler.daily import build_scheduler

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)


async def main() -> None:
    if not TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN is not set.")
        sys.exit(1)

    logger.info("Starting EngBot…")

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("engineering", cmd_engineering))
    app.add_handler(CommandHandler("economy", cmd_economy))
    app.add_handler(CommandHandler("energy", cmd_energy))
    app.add_handler(CommandHandler("agriculture", cmd_agriculture))
    app.add_handler(CommandHandler("nigeria", cmd_nigeria))
    app.add_handler(CommandHandler("lifestyle", cmd_lifestyle))
    app.add_handler(CommandHandler("cleanup", cmd_cleanup))
    app.add_handler(CommandHandler("global", cmd_global))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    scheduler = build_scheduler(app.bot)

    async with app:
        scheduler.start()
        logger.info("Bot is running. Press Ctrl+C to stop.")
        await app.initialize()
        await app.start()
        await app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
        try:
            await asyncio.Event().wait()
        except (KeyboardInterrupt, SystemExit):
            pass
        finally:
            scheduler.shutdown()
            await app.updater.stop()
            await app.stop()


if __name__ == "__main__":
    asyncio.run(main())