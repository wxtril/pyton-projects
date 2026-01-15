from telebot import types
from config import bot, CHANNEL_ID
from storage import pending_posts

def get_previewpost_text(message):
    user_id = message.from_user.id
    text1 = message.text
    
    if text1.startswith('/'):
        bot.send_message(user_id, "❌ Введи текст поста, а не команду")
        return
    
    pending_posts[user_id] = text1
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("✅ Отправить", callback_data="post_send"),
        types.InlineKeyboardButton("❌ Отменить", callback_data="post_cancel")
    )
    bot.send_message(user_id, f"📋 Текст принят:\n\n{text1}", reply_markup=markup)

def register_post_handlers(bot):
    @bot.message_handler(commands=['post'])
    def post_command(message):
        msg = bot.send_message(
            message.chat.id,
            "✍️ Напиши текст для поста в канал:"
        )
        bot.register_next_step_handler(msg, get_previewpost_text)
    
    @bot.callback_query_handler(func=lambda call: call.data.startswith("post_"))
    def handle_post_buttons(call):
        user_id = call.from_user.id
        
        if user_id not in pending_posts:
            bot.answer_callback_query(call.id, "❌ Нет активного поста")
            return
        
        if call.data == "post_send":
            text = pending_posts[user_id]
            try:
                bot.send_message(CHANNEL_ID, f"{text}\n\nСообщение было добавлено ботом!")
                bot.send_message(user_id, "✅ Пост успешно опубликован!")
            except Exception as e:
                bot.send_message(user_id, f"❌ Ошибка: {str(e)}")
            finally:
                if user_id in pending_posts:
                    del pending_posts[user_id]
        
        elif call.data == "post_cancel":
            if user_id in pending_posts:
                del pending_posts[user_id]
            bot.send_message(user_id, "❌ Публикация отменена")
        
        bot.answer_callback_query(call.id)