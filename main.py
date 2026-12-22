import logging
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import settings
from handlers.command import router as command_router
from handlers.tg_text import router as text_router
from handlers.translator import router as translator_router

async def main():
    logging.basicConfig(level=logging.INFO)

    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(command_router)
    dp.include_router(translator_router)
    dp.include_router(text_router)

    async with Bot(token=settings.bot_token) as bot:
        await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
