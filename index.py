from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📈 *Smart Trading Pro*\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "🔥 Welcome to the #1 Trading Assistant Bot\n\n"
        "🔎 *Trending Keywords:*\n"
        "💰 #BTC   📉 #Forex   📊 #Stocks\n"
        "📡 #Signals   📢 #News   📚 #Educational\n\n"
        "✅ *Daily Market Updates Available*\n"
        "📊 Real-time Crypto, Forex & Stock Alerts\n"
        "⚡ Accurate Signals | Fast Updates\n\n"
        "📌 *Join Official Channel:*\n"
        "👉 https://t.me/+RFuvR-aO85IxNzE1\n\n"
        "💬 For queries or support:\n"
        "👉 DM us on the channel above.\n"
        "━━━━━━━━━━━━━━━━━━"
    )

    await update.message.reply_text(
        text,
        disable_web_page_preview=True,
        parse_mode="Markdown"
    )

# Main
if __name__ == "__main__":
    TOKEN = "8507330619:AAHwmTQHeOZBwo-jgmnrBNTNkbohwofcX0M"  # apna token yahan daalo

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Bot is running...")
    app.run_polling()
