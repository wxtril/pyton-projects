from email import message
from telebot import types
import telebot;
import requests;
CHANNEL_ID = '@wxtrilq_myURL'
bot = telebot.TeleBot('8499061437:AAGfn2iTL4XW5Gjf1YFFj9TA1J0_6VF9SFY')
pending_posts = {}
#Банальные команды бота
def get_previewpost_text(message):
  user_id = message.from_user.id
  text1 = message.text
  pending_posts[user_id] = text1
  markup = types.InlineKeyboardMarkup()
  markup.add(
    types.InlineKeyboardButton("Отправить", callback_data="post_send"),
    types.InlineKeyboardButton("Отменить", callback_data="post_cancel"))
  bot.send_message(user_id, f"Текст принят:\n{text1}", reply_markup = markup)

def get_dayplan_text(message):
    text2 = message.text
    bot.send_message(
        message.from_user.id,
        f"Принял \nВот твои планы на сегодня:\n{text2}\nБуду ждать твоих прорывов")
@bot.callback_query_handler(func=lambda call: call.data.startswith("post_"))
def handle_post_buttons(call):
  user_id = call.from_user.id
  if user_id not in pending_posts:
    bot.answer_callback_query(call.id, "Нет активного поста")
    return
  if call.data == "post_send":
    text = pending_posts[user_id]
    bot.send_message(CHANNEL_ID, f"{text}\n\n Сообщение было добавлено ботом!")
    bot.send_message(user_id, "Пост опубликован")
    del pending_posts[user_id]
  elif call.data =="post_cancel":
    del pending_posts[user_id]
    bot.send_message(user_id, "Публикация отменена")
    bot.answer_callback_query(call.id)
@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    if message.text == "Привет":
     bot.send_message(message.from_user.id, "Привет, для помощи напиши /help")
    elif message.text == "/help":
     bot.send_message(message.from_user.id, "Вот список моих команд: /post - Опубликовать текст в тг канал")
    elif message.text == "/day":
      msg = bot.send_message(message.from_user.id, "Напиши свои планы на сегодня!")
      bot.register_next_step_handler(msg, get_dayplan_text)
    elif message.text == "/post":
     msg = bot.send_message(message.chat.id,"Напиши текст, который хочешь запостить")
     bot.register_next_step_handler(msg, get_previewpost_text)
    else:
     bot.send_message(message.from_user.id, "Я не понимамю, напиши /help")
bot.polling(none_stop=True, interval=0)