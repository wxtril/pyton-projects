import telebot
from config import bot

from handlers.common import register_common_handlers
from handlers.post import register_post_handlers
from handlers.day import register_day_handlers

bot = telebot.TeleBot('8499061437:AAGfn2iTL4XW5Gjf1YFFj9TA1J0_6VF9SFY')

register_common_handlers(bot)
register_post_handlers(bot)
register_day_handlers(bot)

bot.polling(none_stop=True)
