from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import anthropic

TELEGRAM_TOKEN = "8643433601:AAG6JCCNMb9xFXcxOfkyBevqAgxY_FXlHw4"
CLAUDE_API_KEY = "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"

client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    response = client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )

    answer = response.content[0].text

    await update.message.reply_text(answer)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

print("Bot đang chạy...")

app.run_polling()