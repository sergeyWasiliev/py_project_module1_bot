from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def make_keyboard_column(buttons: list[list[str]]) -> ReplyKeyboardMarkup:
    row_buttons = [[KeyboardButton(text=button) for button in row]for row in buttons]
    return ReplyKeyboardMarkup(keyboard=row_buttons, resize_keyboard=True)

def make_keyboard_row(buttons: list[str]) -> ReplyKeyboardMarkup:
    row_buttons = [KeyboardButton(text=button) for button in buttons]
    return ReplyKeyboardMarkup(keyboard=[row_buttons], resize_keyboard=True)

def make_keyboard_from_dict(
    lang_by_button: dict[str, str],
    buttons_per_row: int = 3,
) -> ReplyKeyboardMarkup:
    keys = list(lang_by_button.keys())
    rows = [[KeyboardButton(text=button) for button in keys[i:i+buttons_per_row]]for i in range(0, len(keys), buttons_per_row)]
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)
