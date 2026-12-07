
import DML
import DQL
import jdatetime
import logging
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from text import TEXTS


def report_handlers(bot, GET_USER, GET_CATEGORIES):

    @bot.callback_query_handler(func=lambda call: call.data in ['report_overall', 'report_monthly'])
    def report_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        data = call.data

        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]

        if data == 'report_overall':

            bot.answer_callback_query(
                call_id, TEXTS['report_request_registered'])

            expense = DQL.SELECT_amount_EXPENSE_report(user_id)
            income = DQL.SELECT_amount_Income_report(user_id)

            big_categories = DQL.SELECT_EXPENSES_BY_CATEGORY_report(user_id)
            categories = GET_CATEGORIES(user_id)

            EXPENSES_BY_CATEGORY_report = {}

            for i in big_categories:
                category_id = i[0]

                for j in categories:
                    if category_id == j[0]:
                        EXPENSES_BY_CATEGORY_report[j[1]] = i[1]

            text = ''

            for name, amount in EXPENSES_BY_CATEGORY_report.items():
                text += TEXTS['report_category_amount'].format(
                    name=name, amount=amount)

            bot.send_message(
                cid,
                TEXTS['report_overall_title'] + '\n\n' +
                TEXTS['report_total_income'].format(income=income) + '\n' +
                TEXTS['report_total_expense'].format(expense=expense) + '\n' +
                TEXTS['report_net_income'].format(
                    net_income=int(income) - int(expense)
                ) + '\n\n' + text
            )
            logging.info("Overall report sent")

        elif data == 'report_monthly':

            bot.answer_callback_query(
                call_id, TEXTS['report_request_registered'])

            markup = InlineKeyboardMarkup()

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_farvardin'], callback_data='report_month_1'),
                InlineKeyboardButton(
                    TEXTS['month_ordibehesht'], callback_data='report_month_2'),
                InlineKeyboardButton(
                    TEXTS['month_khordad'], callback_data='report_month_3')
            )

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_tir'], callback_data='report_month_4'),
                InlineKeyboardButton(
                    TEXTS['month_mordad'], callback_data='report_month_5'),
                InlineKeyboardButton(
                    TEXTS['month_shahrivar'], callback_data='report_month_6')
            )

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_mehr'], callback_data='report_month_7'),
                InlineKeyboardButton(
                    TEXTS['month_aban'], callback_data='report_month_8'),
                InlineKeyboardButton(
                    TEXTS['month_azar'], callback_data='report_month_9')
            )

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_dey'], callback_data='report_month_10'),
                InlineKeyboardButton(
                    TEXTS['month_bahman'], callback_data='report_month_11'),
                InlineKeyboardButton(
                    TEXTS['month_esfand'], callback_data='report_month_12')
            )

            bot.send_message(
                cid,
                TEXTS['report_month_prompt'],
                reply_markup=markup
            )

    @bot.callback_query_handler(func=lambda call: call.data.startswith('report_month'))
    def report_month(call):

        call_id = call.id
        cid = call.message.chat.id
        data = call.data

        bot.answer_callback_query(call_id, TEXTS['report_request_registered'])
        month = int(data.split('_')[-1])
        year = jdatetime.date.today().year

        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]

        expense = DQL.SELECT_amount_EXPENSE_report_month(
            user_id, month, year
        )

        income = DQL.SELECT_amount_Income_report_month(
            user_id, month, year
        )

        big_categories = DQL.SELECT_EXPENSES_BY_CATEGORY_report_month(
            user_id, month, year
        )

        categories = GET_CATEGORIES(user_id)

        EXPENSES_BY_CATEGORY_report_month = {}

        for i in big_categories:
            category_id = i[0]

            for j in categories:
                if category_id == j[0]:
                    EXPENSES_BY_CATEGORY_report_month[j[1]] = i[1]

        text = ''

        if EXPENSES_BY_CATEGORY_report_month:

            for name, amount in EXPENSES_BY_CATEGORY_report_month.items():
                text += TEXTS['report_category_amount'].format(
                    name=name, amount=amount)

        else:
            text = TEXTS['report_no_expenses']
        bot.send_message(
            cid,
            TEXTS['report_monthly_title'].format(
                month=jdatetime.date.j_months_fa[month - 1],
                year=year
            ) + '\n\n' +
            TEXTS['report_total_income'].format(income=income) + '\n' +
            TEXTS['report_total_expense'].format(expense=expense) + '\n' +
            TEXTS['report_net_income'].format(
                net_income=int(income) - int(expense)
            ) + '\n\n' + text
        )
        logging.info("Monthly report sent")
