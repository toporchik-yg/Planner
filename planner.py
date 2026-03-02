import psycopg2
from psycopg2._psycopg import connection
from psycopg2.extras import DictCursor

import datetime
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('TOKEN')
password_db = os.getenv('password')
user_db = os.getenv('user')

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def welcome_message(message):
    bot.send_message(message.chat.id, 'Привет! Хочешь вести таймтрекер?')

if __name__ == '__main__':
    bot.polling()