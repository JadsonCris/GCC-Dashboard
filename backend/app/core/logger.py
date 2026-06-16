from pathlib import Path

from loguru import logger

Path("logs").mkdir(parents=True, exist_ok=True)

logger.add(
    "logs/backend.log",
    rotation="10 MB",
    retention="30 days"
)

def get_logger():
    return logger
