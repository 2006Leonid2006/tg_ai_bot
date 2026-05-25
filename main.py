import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import AsyncOpenAI

# Твои ключи из переменных окружения
TOKEN = os.getenv("TELEGRAM_TOKEN")
API_KEY = os.getenv("OPENROUTER_API_KEY")

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

bot = Bot(token=TOKEN)
dp = Dispatcher()
user_context = {}

def load_prompt():
    """Считывает промпт из внешнего текстового файла."""
    try:
        with open("prompt.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "Ты — токсичный тролль. Будь краток."

@dp.message(Command("start"))
async def start(message: types.Message):
    user_context[message.from_user.id] = []
    await message.answer("Оу, привет! Чем я могу тебе помочь, дружище?")

@dp.message()
async def handle_message(message: types.Message):
    user_id = message.from_user.id
    if user_id not in user_context:
        user_context[user_id] = []

    user_context[user_id].append({"role": "user", "content": message.text})
    user_context[user_id] = user_context[user_id][-10:]

    # Загружаем промпт из файла
    system_prompt = load_prompt()
    messages_for_llm = [{"role": "system", "content": system_prompt}] + user_context[user_id]

    try:
        response = await client.chat.completions.create(
            model="google/gemini-2.0-flash-lite-001",
            messages=messages_for_llm,
            temperature=1.2,
            max_tokens=30,
            extra_headers={"HTTP-Referer": "http://localhost", "X-Title": "Toxic Lab"}
        )
        answer = response.choices[0].message.content
        user_context[user_id].append({"role": "assistant", "content": answer})
        await message.answer(answer)
    except Exception as e:
        await message.answer(f"API отъехало. Ошибка: {e}")

async def main():
    print("Бот v10 запущен с внешним промптом...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())