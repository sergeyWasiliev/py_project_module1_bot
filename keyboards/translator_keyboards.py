from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def make_keyboard_column(buttons: list[list[str]]) -> ReplyKeyboardMarkup:
    row_buttons = [[KeyboardButton(text=button) for button in row]for row in buttons]
    return ReplyKeyboardMarkup(keyboard=row_buttons, resize_keyboard=True)

def make_keyboard_row(buttons: list[str]) -> ReplyKeyboardMarkup:
    row_buttons = [KeyboardButton(text=button) for button in buttons]
    return ReplyKeyboardMarkup(keyboard=[row_buttons], resize_keyboard=True)