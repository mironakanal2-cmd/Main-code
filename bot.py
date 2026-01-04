import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# Токен из переменных окружения Render
TOKEN = os.environ.get('8402620074:AAHXQiR7E0rq16MwiTsWPS2Y0D72WaFFn5M')
CHANNEL_LINK = "https://t.me/+6Llv5Pt4l4diMGQy"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [[InlineKeyboardButton("🔐 Вступить в приватный канал", url=CHANNEL_LINK)]]
    
    await update.message.reply_text(
        f"Привет, {user.first_name}!\n\n"
        "Нажмите кнопку ниже для вступления в закрытый канал:\n"
        "✅ Заявки принимаются автоматически!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
    print(f"Пользователь {user.id} запустил бота")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("🤖 Бот запускается на Render...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
