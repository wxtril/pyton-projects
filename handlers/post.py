from telebot import types
from config import CHANNEL_ID
from storage import pending_posts


def register_post_handlers(bot):

    @bot.message_handler(commands=["post"])
    def post(message):
        msg = bot.send_message(
            message.chat.id,
            "Напиши текст, который хочешь запостить"
        )
        bot.register_next_step_handler(msg, get_previewpost_text)

    def get_previewpost_text(message):
        user_id = message.from_user.id
        text1 = message.text

        pending_posts[user_id] = text1

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("Отправить", callback_data="post_send"),
            types.InlineKeyboardButton("Отменить", callback_data="post_cancel")
        )

        bot.send_message(
            user_id,
            f"Текст принят:\n{text1}",
            reply_markup=markup
        )

    @bot.callback_query_handler(func=lambda call: call.data.startswith("post_"))
    def handle_post_buttons(call):
        user_id = call.from_user.id

        if user_id not in pending_posts:
            bot.answer_callback_query(call.id, "Нет активного поста")
            return

        if call.data == "post_send":
            text = pending_posts[user_id]
            bot.send_message(CHANNEL_ID, text)
            bot.send_message(user_id, "Пост опубликован")
            del pending_posts[user_id]

        elif call.data == "post_cancel":
            del pending_posts[user_id]
            bot.send_message(user_id, "Публикация отменена")

        bot.answer_callback_query(call.id)
