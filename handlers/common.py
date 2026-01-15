def register_common_handlers(bot):
    @bot.message_handler(content_types=['text'])
    def get_text_messages(message):
     if message.text == "Привет":
      bot.send_message(message.from_user.id, "Привет, для помощи напиши /help")
     elif message.text == "/help":
      bot.send_message(message.from_user.id, "Вот список моих команд: /post - Опубликовать текст в тг канал")
