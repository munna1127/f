import os
from telegram import KeyboardButton, ReplyKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Environment variables from Render
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    button = KeyboardButton("🎁 Get Free Recharge", request_contact=True)
    reply_markup = ReplyKeyboardMarkup([[button]], resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        "Welcome! 🎉 Click below to claim your free recharge:",
        reply_markup=reply_markup
    )

# Handle contact
async def get_contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.contact:
        phone_number = update.message.contact.phone_number
        first_name = update.message.contact.first_name
        user_id = update.message.contact.user_id

        await update.message.reply_text("✅ Verification successful! Please wait for your reward 🎁")

        # Forward details to Admin
        await context.bot.send_message(
            ADMIN_ID,
            f"📲 New Verified User:\n👤 Name: {first_name}\n📱 Phone: {phone_number}\n🆔 UserID: {user_id}"
        )
    else:
        await update.message.reply_text("❌ Verification failed. Please try again.")

# Main function
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.CONTACT, get_contact))
    app.run_polling()

if __name__ == "__main__":
    main()
