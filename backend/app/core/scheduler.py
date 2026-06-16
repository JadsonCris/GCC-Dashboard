from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from app.core.config import settings
from app.core.logger import get_logger
from app.jobs.refresh_all import refresh_all

scheduler = BackgroundScheduler()
logger = get_logger()

def refresh():
    logger.info("Starting scheduled data refresh")
    refresh_all()
    logger.info("Scheduled data refresh finished")

def start_scheduler():
    if scheduler.running:
        return

    scheduler.add_job(
        refresh,
        "interval",
        minutes=settings.REFRESH_MINUTES,
        id="refresh_all",
        max_instances=1,
        coalesce=True,
        replace_existing=True,
    )
    scheduler.start()
    logger.info("Scheduler started")

def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown()
        logger.info("Scheduler stopped")
