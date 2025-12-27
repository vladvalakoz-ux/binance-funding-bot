import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from binance import get_tokens

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Binance Funding Bot\n"
        "/funding — токени з funding ≥ 0.2%"
    )

async def funding(update: Update, context: ContextTypes.DEFAULT_TYPE):
    data = get_tokens()
    if not data:
        await update.message.reply_text("Нема токенів з funding ≥ 0.2%")
        return

    msg = "📊 Funding ≥ 0.2%\n\n"
    for sym, rate in data[:20]:
        icon = "🟢" if rate > 0 else "🔴"
        msg += f"{icon} {sym}: {rate:.3f}%\n"

    await update.message.reply_text(msg)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("funding", funding))
    app.run_polling()

if __name__ == "__main__":
    main()
