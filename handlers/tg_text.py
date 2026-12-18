from aiogram import F, Router, Bot
from aiogram.types import Message, FSInputFile

from config import BASE_DIR

router = Router()

POKA_PHOTO = BASE_DIR / "media" / "poka.png"

@router.message(F.text)
async def echo_text(message: Message, bot: Bot):
    text = message.text.lower()
    print(text)
    if text == "/stop":
        await message.answer("Хорошо останавливаемся")
        # await dp.stop_polling()
    elif text == "привет":
        await message.reply("Привет как дела?")
    elif "пока" in text:
        photo = FSInputFile(POKA_PHOTO)
        await message.answer_photo(photo=photo, caption="До встречи! 👋")
    else:
        await bot.send_message(message.chat.id, "Пока я не знаю этого")