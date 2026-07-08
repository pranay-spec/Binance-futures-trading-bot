from loguru import logger
import sys
import os

os.makedirs("logs", exist_ok=True)

# Remove default console logger
logger.remove()

# Save logs only to file
logger.add(
    "logs/trading_bot.log",
    level="INFO",
    rotation="1 MB",
    retention="7 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
)