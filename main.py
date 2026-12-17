import logging
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from config import settings

logging.basicConfig(level=logging.INFO)

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Бот на старте. Напиши что-нибудь позже.")


@dp.message(Command("test", ignore_case=True))
async def cmd_test(message: Message) -> None:
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Тестовая команда.")


@dp.message(Command("miron", ignore_case=True))
async def cmd_miron(message: Message) -> None:
    await message.answer(f"""
Мирон: 11 лет, школа №26 
    Тел.:  +7{settings.telethon_miron}
                        """)


async def main():
    async with Bot(token=settings.bot_token) as bot:
        await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
