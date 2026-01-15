from config import bot
import handlers.common as common
import handlers.post as post
import handlers.day as day

# Регистрируем все обработчики
common.register_common_handlers(bot)
post.register_post_handlers(bot)
day.register_day_handlers(bot)

print("🤖 Бот запускается...")
bot.polling(none_stop=True, interval=0)