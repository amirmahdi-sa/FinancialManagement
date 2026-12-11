from Config1 import API_TOKEN
from telebot.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from text import TEXTS
import telebot
import DML
import DQL
import get_info
import category
import transaction
import budgets
import report
import logging
import os
os.makedirs('logs', exist_ok=True)


logging.basicConfig(
    filename=os.path.join('logs', 'filmate.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding='utf-8'
)

logging.basicConfig(level=logging.INFO)
bot = telebot.TeleBot(API_TOKEN)

user_step = dict()
transaction_edit_message_id = {}


def listener(messages):
    for m in messages:
        if m.content_type == 'text':
            logging.info(
                "Message received | User: %s | Chat ID: %s",
                m.from_user.username,
                m.chat.id
            )


bot.set_update_listener(listener)


def GET_USER(username):
    user = DQL.SELECT_USER(username)
    return user


def GET_CATEGORIES(user_id):
    category = DQL.SELECT_CATEGORIES(user_id)
    return category


def CONVERT_NUMBER(number):
    return number.translate(
        str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
    )


@bot.message_handler(commands=['start'])
def send_welcome(message):
    cid = message.chat.id
    username = message.from_user.username or f"user_{message.from_user.id}"
    name = message.from_user.first_name

    if GET_USER(username) is None:
        DML.INSERT_USER(name, username)
    user = GET_USER(username)
    user_id = user[0]
    logging.info("User started the bot | User ID: %s", user_id)

    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(
        TEXTS['menu_transactions'],
        TEXTS['menu_categories'],
        TEXTS['menu_budgets'],
        TEXTS['menu_reports'],
        TEXTS['menu_user_info'],
        TEXTS['menu_help']
    )
    bot.send_message(
        cid,
        TEXTS['welcome'],
        reply_markup=keyboard
    )


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_transactions'])
def transactions_menu(message):
    cid = message.chat.id
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(TEXTS['transaction_add'], callback_data='transaction_add'),
               InlineKeyboardButton(TEXTS['transaction_list'], callback_data='transaction_list'))

    markup.add(InlineKeyboardButton(TEXTS['transaction_edit'], callback_data='transaction_edit'),
               InlineKeyboardButton(TEXTS['transaction_delete'], callback_data='transaction_delete'))
    sent_msg_edit = bot.send_message(
        cid, TEXTS['transactions_title'], reply_markup=markup)
    transaction_edit_message_id[cid] = sent_msg_edit.message_id


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_categories'])
def categories(message):
    cid = message.chat.id
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(TEXTS['category_add'], callback_data='category_add'),
               InlineKeyboardButton(TEXTS['category_list'], callback_data='category_list'))
    markup.add(InlineKeyboardButton(TEXTS['category_edit'], callback_data='category_edit'),
               InlineKeyboardButton(TEXTS['category_delete'], callback_data='category_delete'))
    bot.send_message(cid, TEXTS['categories_title'], reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_budgets'])
def budget(message):
    cid = message.chat.id
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(TEXTS['budget_add'], callback_data='budget_add'),
               InlineKeyboardButton(TEXTS['budget_show'], callback_data='budget_show'))
    markup.add(InlineKeyboardButton(TEXTS['budget_edit'], callback_data='budget_edit'),
               InlineKeyboardButton(TEXTS['budget_delete'], callback_data='budget_delete'))
    bot.send_message(cid, TEXTS['budgets_title'], reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_reports'])
def reports(message):
    cid = message.chat.id
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(TEXTS['report_overall'], callback_data='report_overall'),
               InlineKeyboardButton(TEXTS['report_monthly'], callback_data='report_monthly'))
    bot.send_message(cid, TEXTS['reports_title'], reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_user_info'])
def get_info_handler(message):
    get_info.get_info(bot, message)


@bot.message_handler(func=lambda message: message.text == TEXTS['menu_help'])
def help(message):
    cid = message.chat.id
    text = TEXTS['help_title'] + '\n'

    for command, desc in TEXTS['help_menu'].items():
        text += f'{command}  :   {desc}\n\n'

    bot.send_message(cid, text)


category.category(bot, user_step)

transaction.register_handlers(
    bot,
    user_step,
    transaction_edit_message_id,
    GET_USER,
    GET_CATEGORIES
)

budgets.budgets_handlers(bot, user_step, GET_USER, GET_CATEGORIES)

report.report_handlers(bot, GET_USER, GET_CATEGORIES)


@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, TEXTS['unknown_message'])


logging.info("Bot started")
bot.infinity_polling()
