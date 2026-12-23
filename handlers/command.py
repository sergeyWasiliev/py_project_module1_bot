from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, User

from config import settings
from keyboards.keyboards import kb_start


router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    print(message.model_dump_json(indent=2, ensure_ascii=False))

    await state.clear()
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(
        f"Привет, {first_name}! Бот на старте. Напиши что-нибудь.",
        reply_markup=kb_start,
    )


@router.message(Command("test", ignore_case=True))
async def cmd_test(message: Message) -> None:
    first_name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(f"Привет, {first_name}! Тестовая команда.")


# async def send_start_screen(
#     message: Message,
#     state: FSMContext,
#     *,
#     user: User | None = None,
# ) -> None:
#     await state.clear()
#     u = user or message.from_user
#     first_name = u.first_name if u else "друг"
#     await message.answer(
#         f"Привет, {first_name}! Бот на старте. Напиши что-нибудь.",
#         reply_markup=kb_start,
#     )
