# bot.py
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler

# 🔑 Token (Railway me environment variable use karo)
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable not set!")

# 🔹 Source channels usernames mapped to placeholder names
SOURCE_CHANNELS = {
    "cryptocoachlk": "@rehan",
    "raheel11014": "@raheel"
}

# 🔹 Destination channels
DEST_CHANNELS = ["@icsrehan", "@ics512"]

# --- /start command ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalam o Alaikum 👋\n"
        "🤖 Crypto Ustad Bot\n"
        "📊 Free crypto signals & market updates\n\n"
        "Commands:\n"
        "btc  → BTC update\n"
        "eth  → ETH update\n"
        "signal → Aaj ka signal\n\n"
        "⚠️ Not financial advice"
    )

# --- User commands handler ---
async def handle_user_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "btc":
        await update.message.reply_text(
            "📈 BTC Update:\nMarket sideways hai\nResistance strong hai\nEntry apni research se lo\n\n⚠️ Not financial advice"
        )
    elif text == "eth":
        await update.message.reply_text(
            "📊 ETH Update:\nTrend stable lag raha hai\nHigh risk avoid karo\n\n⚠️ Not financial advice"
        )
    elif text == "signal":
        await update.message.reply_text(
            "🔥 Aaj ka Signal:\nMarket observe karo\nClear setup ka wait karo\n\n⚠️ Not financial advice"
        )
    else:
        await update.message.reply_text("BTC / ETH / SIGNAL likho")

# --- Forward text messages only ---
async def forward_channel_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_username = update.effective_chat.username
    if chat_username in SOURCE_CHANNELS:
        # Sirf text messages forward karo
        if update.message.text:
            message_text = update.message.text
            # Replace @ mentions with placeholders
            message_text = message_text.replace("@", SOURCE_CHANNELS[chat_username])
            # Forward to all destination channels
            for dest in DEST_CHANNELS:
                await context.bot.send_message(chat_id=dest, text=message_text)

# --- Main function ---
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # Command handler
    app.add_handler(CommandHandler("start", start))
    
    # User command messages
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_user_message))
    
    # Channel forwarding messages
    app.add_handler(MessageHandler(filters.TEXT & filters.ChatType.CHANNEL, forward_channel_message))

    print("✅ Bot fully LIVE & Forwarding is active...")
    app.run_polling()

if __name__ == "__main__":
    main()
