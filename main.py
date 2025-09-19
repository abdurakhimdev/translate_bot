import logging
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command
from deep_translator import GoogleTranslator


TOKEN = "8478774416:AAGPGyE6YFYY6HNRFp3GcUxeHMkvV2aPzd4"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer("Salom! Menga so'z yozing men uni ingliz tiliga o'girib beraman.\n\n"
                         "❗ Agar tarjima topilmasa, yozgan so‘zingizni o‘zini qaytaraman.")
    
@dp.message(F.text)
async def translate_text(message: Message):
    text = message.text.strip()

    try:
        result = GoogleTranslator(source="uz", target="en").translate(text)
        if result and result.lower() != text.lower():
            await message.answer(f"🇬🇧 {text} → **{result}**")
        else:
            await message.answer(f"❌ Tarjima topilmadi, qaytaraman: {text}")
    except Exception:
        await message.answer(f"⚠️ Xatolik yuz berdi, qaytaraman: {text}")

async def main():
    print("🤖 Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

# @men_translate_bot