import asyncio
import logging
import sys
from pathlib import Path

# Корень проекта в PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from aiogram import Bot, Dispatcher
from backend.config import settings
from bot.handlers import router
from bot.api_client import api_client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(PROJECT_ROOT / "bot.log"),
    ],
)
logger = logging.getLogger(__name__)


async def main():
    if not settings.BOT_TOKEN or settings.BOT_TOKEN == "YOUR_REAL_BOT_TOKEN_HERE":
        logger.error("Укажите реальный BOT_TOKEN в файле .env")
        return

    bot = Bot(token=settings.BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    await api_client.start()
    await bot.delete_webhook(drop_pending_updates=True)

    logger.info("Бот запущен")
    logger.info("API URL: %s", settings.API_URL)
    logger.info("Mini App URL: %s", settings.MINI_APP_URL)

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await api_client.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
