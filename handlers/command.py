from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from config import settings
from keyboards.keyboards import kb_1


router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    print(message.model_dump_json(indent=2, ensure_ascii=False))
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Бот на старте. Напиши что-нибудь.", reply_markup=kb_1)


@router.message(Command("test", ignore_case=True))
async def cmd_test(message: Message) -> None:
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Тестовая команда.")


@router.message(Command("miron", ignore_case=True))
async def cmd_miron(message: Message) -> None:
    await message.answer(f"""
Мирон: 11 лет, школа №26 
    Тел.:  +7{settings.telethon_miron}
                        """)

