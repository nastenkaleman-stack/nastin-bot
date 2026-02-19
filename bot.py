import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# ==========================
# НАСТРОЙКИ
# ==========================

TELEGRAM_BOT_TOKEN = "8454374304:AAHugOgEOb8OUCQOQGiXvFjFk6VBQMqGJKM"
OPENAI_API_KEY = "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"

OPENAI_URL = "https://api.openai.com/v1/chat/completions"
MODEL = "gpt-4o-mini"

# ==========================
# ФУНКЦИИ
# ==========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! 👋\nЯ GPT-бот.\nПросто напиши мне сообщение."
    )

def ask_openai(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Ты полезный ассистент."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    response = requests.post(OPENAI_URL, headers=headers, json=data)

    if response.status_code != 200:
        return f"Ошибка OpenAI: {response.text}"

    result = response.json()
    return result["choices"][0]["message"]["content"]

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    reply = ask_openai(user_text)
    await update.message.reply_text(reply)

# ==========================
# ЗАПУСК БОТА
# ==========================

def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
