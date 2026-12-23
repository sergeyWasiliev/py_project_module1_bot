from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup

from keyboards.keyboards import kb_start
from keyboards.translator_keyboards import make_keyboard_from_dict
from keyboards.translator_keyboards import translate_actions_keyboard


from type_buttons.lang_buttons import LANG_BY_BUTTON

router = Router()

class TranslateState(StatesGroup):
    choose_lang = State()
    wait_text = State()

@router.message(Command("translate"))
async def translate_start(message: Message, state: FSMContext):
    await state.set_state(TranslateState.choose_lang)
    await message.answer("На какой язык переводим?", reply_markup=make_keyboard_from_dict(LANG_BY_BUTTON, 3))

@router.message(TranslateState.choose_lang, F.text.in_(LANG_BY_BUTTON))
async def translate_choose_lang(message: Message, state: FSMContext):
    lang = LANG_BY_BUTTON[message.text]

    await state.update_data(target_lang=lang)
    await state.set_state(TranslateState.wait_text)
    await message.answer(
        f"Пришли текст для перевода на {lang}.",
        reply_markup=ReplyKeyboardRemove(),
    )

@router.message(TranslateState.wait_text, F.text)
async def translate_wait_text(message: Message, state: FSMContext):
    data_state = await state.get_data()
    target_lang = data_state["target_lang"]
    user_text = message.text

    result = f"(заглушка) Перевод на {target_lang}: {user_text}"
    await message.answer(result, reply_markup=translate_actions_keyboard())

@router.callback_query(F.data == "translate:finish")
async def translate_finish(callback:CallbackQuery, state: FSMContext):
    if not isinstance(callback.message, Message):
        await callback.answer("Не удалось обновить чат.", show_alert=True)
        return
    await callback.message.edit_reply_markup(reply_markup=None)
    await state.clear()
    await callback.message.answer("/start", reply_markup=kb_start)
    # await callback.answer() #убирает часики

@router.callback_query(F.data == "translate:change_lang")
async def translate_change_lang(callback:CallbackQuery, state: FSMContext):
    if not isinstance(callback.message, Message):
        await callback.answer("Не удалось обновить чат.", show_alert=True)
        return
    await callback.message.edit_reply_markup(reply_markup=None)
    await translate_start(callback.message, state)
    # await callback.answer() #убирает часики



