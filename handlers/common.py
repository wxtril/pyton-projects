from telebot import types
from config import bot

def register_common_handlers(bot):
    @bot.message_handler(commands=['start'])
    def start_command(message):
        bot.send_message(
            message.chat.id,
            " Привет! Я бот для планов и публикаций.\n\n"
            " Команды:\n"
            "/day - планы на день\n"
            "/post - опубликовать в канал\n"
            "/help - помощь"
        )
    
    @bot.message_handler(commands=['help'])
    def help_command(message):
        bot.send_message(
            message.chat.id,
            "🤖 Доступные команды:\n\n"
            "/day - Управление планами на сегодня\n"
            "/post - Опубликовать текст в канал\n"
            "/help - Эта справка\n\n"
            f"Канал: @wxtrilq_myURL"
        )
    
    @bot.message_handler(func=lambda message: message.text.lower() in ["привет", "привет!", "здравствуй", "хай"])
    def hello_handler(message):
        bot.send_message(
            message.chat.id,
            f"👋 Привет, {message.from_user.first_name}!\n"
            f"Напиши /help для списка команд"
        )