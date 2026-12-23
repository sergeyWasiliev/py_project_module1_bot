from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo
from config import settings

button1 = KeyboardButton(text="/start")
button2 = KeyboardButton(text="/stop")
button3 = KeyboardButton(text="/translate")
button4 = KeyboardButton(text="/test")
button5 = KeyboardButton(text="Привет")
button6 = KeyboardButton(text="Пока")
button7 = KeyboardButton(text="Пока")
webapp_button = KeyboardButton(text="Web приложение",
                               web_app=WebAppInfo(url=settings.webapp_url))

keyboard_start = [
    [button1, button2],
    [button3, button4],
    [button5, webapp_button],
]

keyboard_2 = [
    [button1, button2],
]

kb_start = ReplyKeyboardMarkup(keyboard=keyboard_start, resize_keyboard=True)
kb_2 = ReplyKeyboardMarkup(keyboard=keyboard_2, resize_keyboard=True)
