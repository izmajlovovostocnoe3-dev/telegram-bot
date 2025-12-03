# Самый простой Telegram бот для Railway
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Получаем токен из переменных окружения Railway
TOKEN = os.getenv('BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    await update.message.reply_text(
        f'?? Привет, {user.first_name}!\n'
        f'Я работаю на Railway!'
    )

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /профиль"""
    await update.message.reply_text(
        '?? Это ваш профиль!\n'
        'Позже здесь будет больше информации.'
    )

def main():
    """Запуск бота"""
    print("=" * 50)
    print("Проверка настроек...")
    
    if not TOKEN:
        print("? ОШИБКА: BOT_TOKEN не найден!")
        print("Добавьте переменную BOT_TOKEN в Railway")
        return
    
    print("? Токен найден")
    print("?? Запускаю бота...")
    
    # Создаем приложение бота
    app = Application.builder().token(TOKEN).build()
    
    # Добавляем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("profile", profile))
    app.add_handler(CommandHandler("профиль", profile))
    
    # Запускаем
    print("? Бот запущен и готов к работе!")
    print("=" * 50)
    
    app.run_polling()

if __name__ == '__main__':
    main()