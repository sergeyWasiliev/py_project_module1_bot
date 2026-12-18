from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

button1 = KeyboardButton(text="/start")
button2 = KeyboardButton(text="/stop")
button3 = KeyboardButton(text="/help")
button4 = KeyboardButton(text="/test")
button5 = KeyboardButton(text="Привет")
button6 = KeyboardButton(text="Пока")

keyboard_1 = [
    [button1, button2],
    [button3, button4],
    [button5, button6],
]

keyboard_2 = [
    [button1, button2],
]

kb_1 = ReplyKeyboardMarkup(keyboard=keyboard_1, resize_keyboard=True)
kb_2 = ReplyKeyboardMarkup(keyboard=keyboard_2, resize_keyboard=True)


