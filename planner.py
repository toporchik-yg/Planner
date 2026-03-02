import psycopg2
from psycopg2._psycopg import connection
from psycopg2.extras import DictCursor

import datetime
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
import os

