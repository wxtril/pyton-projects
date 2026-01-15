from telebot import types
from config import bot
from storage import daily_plans

def save_day_plans(message):
    user_id = message.from_user.id
    
    if message.text.startswith('/'):
        bot.send_message(user_id, "❌ Введи планы текстом")
        return
    
    plans = [p.strip() for p in message.text.split('\n') if p.strip()]
    daily_plans[user_id] = plans
    
    plans_text = "\n".join([f"{i+1}. {plan}" for i, plan in enumerate(plans)])
    bot.send_message(user_id, f"✅ Принял! Планы сохранены:\n\n{plans_text}")

def add_day_plans(message):
    user_id = message.from_user.id
    
    if message.text.startswith('/'):
        bot.send_message(user_id, "❌ Введи планы текстом")
        return
    
    new_plans = [p.strip() for p in message.text.split('\n') if p.strip()]
    current_plans = daily_plans.get(user_id, [])
    daily_plans[user_id] = current_plans + new_plans
    
    plans_text = "\n".join([f"{i+1}. {plan}" for i, plan in enumerate(daily_plans[user_id])])
    bot.send_message(user_id, f"✅ Добавлено! Всего планов: {len(daily_plans[user_id])}\n\n{plans_text}")

def register_day_handlers(bot):
    @bot.message_handler(commands=['day'])
    def day_command(message):
        user_id = message.from_user.id
        
        if user_id in daily_plans and daily_plans[user_id]:
            plans = daily_plans[user_id]
            text = "📅 Твои планы на сегодня:\n\n"
            
            for i, plan in enumerate(plans, 1):
                text += f"{i}. {plan}\n"
            
            markup = types.InlineKeyboardMarkup()
            markup.add(
                types.InlineKeyboardButton("🔄 Обновить", callback_data="day_update"),
                types.InlineKeyboardButton("➕ Добавить", callback_data="day_add"),
                types.InlineKeyboardButton("🗑 Очистить", callback_data="day_clear")
            )
            
            bot.send_message(user_id, text, reply_markup=markup)
        else:
            msg = bot.send_message(
                user_id,
                "📝 У тебя нет планов на сегодня.\n"
                "Напиши планы (каждый пункт с новой строки):"
            )
            bot.register_next_step_handler(msg, save_day_plans)
    
    @bot.callback_query_handler(func=lambda call: call.data.startswith("day_"))
    def handle_day_buttons(call):
        user_id = call.from_user.id
        
        if call.data == "day_update":
            msg = bot.send_message(user_id, "✏️ Введи новые планы (каждый пункт с новой строки):")
            bot.register_next_step_handler(msg, save_day_plans)
        
        elif call.data == "day_add":
            msg = bot.send_message(user_id, "➕ Введи дополнительные планы (каждый пункт с новой строки):")
            bot.register_next_step_handler(msg, add_day_plans)
        
        elif call.data == "day_clear":
            if user_id in daily_plans:
                del daily_plans[user_id]
            bot.send_message(user_id, "🗑 Планы очищены!")
        
        bot.answer_callback_query(call.id)