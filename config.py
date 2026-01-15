import json
import os
import telebot

# Полный путь к файлу
current_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(current_dir, 'config.json')

# Читаем config.json
with open(config_path, 'r', encoding='utf-8') as f:
    config = json.load(f)

BOT_TOKEN = config['BOT_TOKEN']
CHANNEL_ID = config['CHANNEL_ID']

bot = telebot.TeleBot(BOT_TOKEN)
