"""
scheduler/daily.py — APScheduler-based daily briefing job
Sends the morning briefing automatically at the configured time.
"""
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from telegram import Bot
from telegram.constants import ParseMode

from config import (
    TELEGRAM_BOT_TOKEN,
    ADMIN_CHAT_ID,
    BRIEFING_HOUR,
    BRIEFING_MINUTE,
    TIMEZONE,
)
from fetchers.news import (
    fetch_engineering,
    fetch_economy,
    fetch_agriculture,
    fetch_energy,
    fetch_global_tech,
    fetch_lifestyle,
)
from utils.formatter import morning_briefing

logger = logging.getLogger(__name__)


async def send_daily_briefing(bot: Bot = None) -> None:
    """
    Fetch fresh data and push the morning briefing to ADMIN_CHAT_ID.
    Also callable manually for testing.
    """
    if not ADMIN_CHAT_ID:
        logger.warning("ADMIN_CHAT_ID not set — skipping scheduled briefing")
        return

    if bot is None:
        bot = Bot(token=TELEGRAM_BOT_TOKEN)

    try:
        text = morning_briefing(
            engineering=fetch_engineering(),
            economy=fetch_economy(),
            agriculture=fetch_agriculture(),
            energy=fetch_energy(),
            global_tech=fetch_global_tech(),
            lifestyle=fetch_lifestyle(),
            username="Chief",
        )
        await bot.send_message(
            chat_id=ADMIN_CHAT_ID,
            text=text,
            parse_mode=ParseMode.MARKDOWN_V2,
            disable_web_page_preview=True,
        )
        logger.info("Daily briefing sent to %s", ADMIN_CHAT_ID)
    except Exception as e:
        logger.error("Failed to send daily briefing: %s", e)


def build_scheduler(bot: Bot) -> AsyncIOScheduler:
    """
    Create and return an AsyncIOScheduler with the daily briefing job.
    Call scheduler.start() after the Application is running.
    """
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)
    scheduler.add_job(
        send_daily_briefing,
        trigger=CronTrigger(
            hour=BRIEFING_HOUR,
            minute=BRIEFING_MINUTE,
            timezone=TIMEZONE,
        ),
        kwargs={"bot": bot},
        id="daily_briefing",
        replace_existing=True,
    )
    logger.info(
        "Scheduler configured: daily briefing at %02d:%02d %s",
        BRIEFING_HOUR,
        BRIEFING_MINUTE,
        TIMEZONE,
    )
    return scheduler
