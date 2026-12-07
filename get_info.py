import DQL
import logging
import jdatetime
from text import TEXTS


def GET_USER(username):
    user = DQL.SELECT_USER(username)
    return user


def get_info(bot, message):
    cid = message.chat.id
    name = message.from_user.first_name
    user_info = message.from_user.username or f"user_{message.from_user.id}"
    user_name = message.from_user.username
    user = GET_USER(user_info)
    sql_time = user[-1]
    registration_date = jdatetime.date.fromgregorian(
        date=sql_time
    )
    registration_date = str(registration_date)

    date = registration_date.split('-')

    registration_date = date[0] + '/' + date[1] + '/' + date[2]
    if user_name:
        bot.send_message(
            cid,
            TEXTS['user_info_welcome'] +
            TEXTS['user_info_name'].format(name=name) +
            TEXTS['user_info_username'].format(username=user_name) +
            TEXTS['user_info_registration_date'].format(
                date=registration_date),
        )
    else:
        bot.send_message(
            cid,
            TEXTS['user_info_welcome'] +
            TEXTS['user_info_name'].format(name=name) +
            TEXTS['user_info_username'].format(
                username=TEXTS['user_info_no_username']
            ) +
            TEXTS['user_info_registration_date'].format(
                date=registration_date),
        )
    logging.info("User information sent")
