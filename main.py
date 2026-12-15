import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import settings

dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Бот на старте. Напиши что-нибудь позже.")

async def main():
    async with Bot(token=settings.bot_token) as bot:
        await dp.start_polling(bot)



if __name__ == '__main__':
    asyncio.run(main())


