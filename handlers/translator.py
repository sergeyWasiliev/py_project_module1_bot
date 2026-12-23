from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup

from keyboards.translator_keyboards import make_keyboard_from_dict
from type_buttons.lang_buttons import LANG_BY_BUTTON

router = Router()

class TranslateState(StatesGroup):
    choose_lang = State()
    wait_text = State()

@router.message(Command("translate"))
async def translate_start(message: Message, state: FSMContext):
    await state.set_state(TranslateState.choose_lang)
    await message.answer("На какой язык переводим?", reply_markup=make_keyboard_from_dict(LANG_BY_BUTTON, 3))
    current = await state.get_state()
    print("FSM state:",current)


