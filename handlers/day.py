from telebot import types
from storage import daily_plans


def register_day_handlers(bot):

    @bot.message_handler(commands=["day"])
    def day(message):
        user_id = message.from_user.id

        if user_id in daily_plans:
            plans = daily_plans[user_id]

            text = "Твои планы на сегодня:\n\n"
            for i, plan in enumerate(plans, 1):
                text += f"{i}. {plan}\n"

            markup = types.InlineKeyboardMarkup()
            markup.add(
                types.InlineKeyboardButton("Обновить", callback_data="day_update"),
                types.InlineKeyboardButton("Добавить", callback_data="day_add"),
                types.InlineKeyboardButton("Очистить", callback_data="day_clear")
            )

            bot.send_message(user_id, text, reply_markup=markup)

        else:
            msg = bot.send_message(
                user_id,
                "Напиши свои планы на сегодня (каждый пункт с новой строки)"
            )
            bot.register_next_step_handler(msg, save_day_plans)

    def save_day_plans(message):
        user_id = message.from_user.id
        plans = message.text.split("\n")

        daily_plans[user_id] = plans

        bot.send_message(
            user_id,
            "Принял 👍\nВот твои планы на сегодня:\n"
            + "\n".join(plans)
            + "\n\nНапиши /day, чтобы посмотреть или изменить их."
        )
