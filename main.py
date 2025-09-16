from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os
from dotenv import load_dotenv

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    info = (
        f"👋 Salom, {user.first_name}!\n\n"
        f"🆔 ID: {user.id}\n"
        f"👤 Username: @{user.username if user.username else 'yo‘q'}\n"
        f"📛 Ism: {user.first_name or ''} {user.last_name or ''}\n"
        f"🌐 Til kodi: {user.language_code}\n"
    )
    await update.message.reply_text(info)

# /info komandasi
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    info = (
        f"📌 Chat ma’lumotlari:\n"
        f"🆔 Chat ID: {chat.id}\n"
        f"👥 Chat turi: {chat.type}\n"
        f"📛 Chat nomi: {chat.title if chat.title else user.first_name}\n"
    )
    await update.message.reply_text(info)

# .env faylini yuklash
load_dotenv()


def main():
    # 🔑 Bot tokeningizni .env dan o‘qiymiz
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise ValueError("TELEGRAM_BOT_TOKEN topilmadi. Iltimos .env faylida sozlang.")

    application = Application.builder().token(token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("info", info))

    print("✅ UserInfoBot ishga tushdi...")
    application.run_polling()

if __name__ == "__main__":
    main()
