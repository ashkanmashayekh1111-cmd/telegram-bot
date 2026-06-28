import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TELEGRAM_TOKEN = "8431791188:AAGM6TIKAIjgbcgjPMEPdZNll54zQWu1wUw"
OPENROUTER_API_KEY = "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"
MODEL = "openai/gpt-4o-mini"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام 👌 بات فعاله")

async def ask_ai(text):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [{"role": "user", "content": text}]
    }

    r = requests.post(url, headers=headers, json=data)
    j = r.json()

    if "choices" in j:
        return j["choices"][0]["message"]["content"]
    return str(j)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ans = await ask_ai(update.message.text)
    await update.message.reply_text(ans)

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
