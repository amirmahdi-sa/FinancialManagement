from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import DML
import DQL
import jdatetime
import logging
from text import TEXTS
budget_data_add = {}
budget_edit_data = {}
budgets_edit_message_id = {}
budget_edit_message_id = {}
budget_delete_message_id = {}


def CONVERT_NUMBER(number):
    return number.translate(
        str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
    )


def budgets_handlers(bot, user_step, GET_USER, GET_CATEGORIES):

    @bot.callback_query_handler(func=lambda call: call.data in ['budget_add', 'budget_show', 'budget_edit', 'budget_delete'])
    def budget_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        username = call.from_user.username or f'user_{call.from_user.id}'

        if data == 'budget_add':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            budget_data_add[cid] = {}
            user = GET_USER(username)
            user_id = user[0]
            categories = GET_CATEGORIES(user_id)
            markup = InlineKeyboardMarkup()
            if len(categories) == 0:
                bot.send_message(
                    cid, TEXTS['budget_no_categories'])
            else:
                for i in categories:
                    markup.add(InlineKeyboardButton(
                        i[1], callback_data=f'budget_category_{i[0]}_{i[1]}'))
                message = bot.send_message(
                    cid, TEXTS['budget_category_prompt'], reply_markup=markup)
                budgets_edit_message_id[cid] = message.message_id
        elif data == 'budget_show':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            markup = InlineKeyboardMarkup()
            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_farvardin'],
                    callback_data=f"budget_list_{TEXTS['month_farvardin']}_month_1"),
                InlineKeyboardButton(
                    TEXTS['month_ordibehesht'],
                    callback_data=f"budget_list_{TEXTS['month_ordibehesht']}_month_2"
                ),
                InlineKeyboardButton(
                    TEXTS['month_khordad'],
                    callback_data=f"budget_list_{TEXTS['month_khordad']}_month_3"
                )
            )

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_tir'],
                    callback_data=f"budget_list_{TEXTS['month_tir']}_month_4"
                ),
                InlineKeyboardButton(
                    TEXTS['month_mordad'],
                    callback_data=f"budget_list_{TEXTS['month_mordad']}_month_5"
                ),
                InlineKeyboardButton(
                    TEXTS['month_shahrivar'],
                    callback_data=f"budget_list_{TEXTS['month_shahrivar']}_month_6"
                )
            )

            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_mehr'],
                    callback_data=f"budget_list_{TEXTS['month_mehr']}_month_7"
                ),
                InlineKeyboardButton(
                    TEXTS['month_aban'],
                    callback_data=f"budget_list_{TEXTS['month_aban']}_month_8"
                ),
                InlineKeyboardButton(
                    TEXTS['month_azar'],
                    callback_data=f"budget_list_{TEXTS['month_azar']}_month_9"
                )
            )
            markup.add(
                InlineKeyboardButton(
                    TEXTS['month_dey'],
                    callback_data=f"budget_list_{TEXTS['month_dey']}_month_10"
                ),
                InlineKeyboardButton(
                    TEXTS['month_bahman'],
                    callback_data=f"budget_list_{TEXTS['month_bahman']}_month_11"
                ),
                InlineKeyboardButton(
                    TEXTS['month_esfand'],
                    callback_data=f"budget_list_{TEXTS['month_esfand']}_month_12"
                )
            )
            bot.send_message(cid, TEXTS['budget_show_month_prompt'],
                             reply_markup=markup)
        elif data == 'budget_edit':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            user = GET_USER(username)
            user_id = user[0]
            budgets = DQL.SELECT_BUDGETS_all(user_id)
            categories = GET_CATEGORIES(user_id)
            markup = InlineKeyboardMarkup()
            if len(budgets) == 0:
                bot.send_message(cid, TEXTS['budget_not_created'])
                return
            for i in budgets:
                amount = i[3]
                budgets_id = i[0]
                cat_name = TEXTS['budget_unknown_category']
                for j in categories:
                    if i[2] == j[0]:
                        cat_name = j[1]
                        break
                markup.add(InlineKeyboardButton(
                    TEXTS['budget_option_label'].format(
                        amount=amount,
                        category=cat_name
                    ), callback_data=f'budget_edit_{budgets_id}'))
            message = bot.send_message(
                cid, TEXTS['budget_edit_prompt'], reply_markup=markup)
            budget_edit_message_id[cid] = message.message_id

        elif data == 'budget_delete':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])

            user = GET_USER(username)
            user_id = user[0]
            budgets = DQL.SELECT_BUDGETS_all(user_id)
            categories = GET_CATEGORIES(user_id)
            markup = InlineKeyboardMarkup()
            if len(budgets) == 0:
                bot.send_message(cid, TEXTS['budget_not_created'])
                return
            for i in budgets:
                amount = i[3]
                budgets_id = i[0]
                cat_name = TEXTS['budget_unknown_category']
                for j in categories:
                    if i[2] == j[0]:
                        cat_name = j[1]
                        break
                markup.add(InlineKeyboardButton(
                    TEXTS['budget_option_label'].format(
                        amount=amount,
                        category=cat_name
                    ), callback_data=f'budget_delete_{budgets_id}'))
            message = bot.send_message(
                cid, TEXTS['budget_delete_prompt'], reply_markup=markup)
            budget_delete_message_id[cid] = message.message_id

    @bot.callback_query_handler(func=lambda call: call.data.startswith('budget_delete_'))
    def budget_date_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]
        list_data = data.split('_')
        budgets = DQL.SELECT_BUDGETS_all(user_id)
        for i in budgets:
            back_data = f'budget_delete_{i[0]}'
            if data == back_data:
                bot.answer_callback_query(call_id, TEXTS['request_registered'])
                budget_id = list_data[2]
                DML.DELETE_BUDGETS(budget_id, user_id)
                bot.send_message(cid, TEXTS['budget_deleted'])
                logging.info("Budget deleted")
                bot.edit_message_reply_markup(
                    cid,
                    budget_delete_message_id[cid],
                    reply_markup=None
                )
                budget_delete_message_id.pop(cid, None)
                break

    @bot.callback_query_handler(func=lambda call: call.data.startswith('budget_edit_'))
    def budget_date_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]
        list_data = data.split('_')
        budgets = DQL.SELECT_BUDGETS_all(user_id)
        for i in budgets:
            back_data = f'budget_edit_{i[0]}'
            if data == back_data:
                budget_edit_data[cid] = list_data[-1]
                bot.answer_callback_query(call_id, TEXTS['request_registered'])
                bot.edit_message_reply_markup(
                    cid,
                    budget_edit_message_id[cid],
                    reply_markup=None
                )

                budget_edit_message_id.pop(cid, None)
                bot.send_message(
                    cid, TEXTS['budget_edit_amount_prompt'])
                user_step[cid] = 'budget_amount_edit'
                break

    @bot.message_handler(
        func=lambda message: user_step.get(
            message.chat.id) == 'budget_amount_edit'
    )
    def budget_amount_edit(message):
        cid = message.chat.id
        username = message.from_user.username or f'user_{message.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]
        budgets_id = budget_edit_data[cid]

        new_amount = CONVERT_NUMBER(message.text.strip())
        if new_amount.isdigit() and int(new_amount) > 0:
            DML.UPDATE_BUDGETS(budgets_id, user_id, new_amount)
            bot.send_message(cid, TEXTS['budget_amount_updated'])
            logging.info("Budget updated")
            user_step.pop(cid, None)
            budget_edit_data.pop(cid, None)
        else:
            bot.send_message(cid, TEXTS['budget_invalid_number'])
            return

    @bot.callback_query_handler(func=lambda call: call.data.startswith('budget_list'))
    def budget_date_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]
        list_data = data.split('_')
        month = int(list_data[-1])
        name_month = list_data[2]
        bot.answer_callback_query(call_id, TEXTS['request_registered'])
        today = jdatetime.date.today()
        year = today.year
        budgets = DQL.SELECT_BUDGETS_month(user_id, month, year)
        categories = GET_CATEGORIES(user_id)
        if len(budgets) == 0:
            bot.send_message(cid, TEXTS['budget_no_month_budgets'])
        else:
            text = TEXTS['budget_month_report_title'].format(month=name_month)
            for bud in budgets:
                category_id = bud[2]
                amount_bud = bud[3]
                category_name = TEXTS['budget_unknown_category']
                for i in categories:
                    if category_id == i[0]:
                        category_name = i[1]
                        break

                spent = DQL.SELECT_CATEGORY_EXPENSE(
                    user_id, category_id, month, year
                )

                remaining = amount_bud - spent

                if amount_bud != 0:
                    percent = (remaining / amount_bud) * 100
                else:
                    percent = 0

                if remaining >= 0:
                    text += (
                        TEXTS['budget_report_category'].format(category=category_name) +
                        TEXTS['budget_report_amount'].format(amount=amount_bud) +
                        TEXTS['budget_report_spent'].format(spent=spent) +
                        TEXTS['budget_report_remaining'].format(remaining=remaining) +
                        TEXTS['budget_report_percent'].format(percent=percent)
                    )

                else:
                    text += (
                        TEXTS['budget_report_category'].format(category=category_name) +
                        TEXTS['budget_report_amount'].format(amount=amount_bud) +
                        TEXTS['budget_report_spent'].format(spent=spent) +
                        TEXTS['budget_report_warning'] +
                        TEXTS['budget_report_extra_expense'].format(
                            amount=-remaining)
                    )

            bot.send_message(cid, text)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('budget_category'))
    def budget_cat_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        data = data.split('_')
        cat_id = int(data[2])
        cat_name = data[3]
        bot.answer_callback_query(call_id, TEXTS['request_registered'])
        budget_data_add[cid]['cat_id'] = cat_id
        bot.send_message(
            cid, TEXTS['budget_amount_category_prompt'].format(category=cat_name))
        bot.edit_message_reply_markup(
            cid,
            budgets_edit_message_id[cid],
            reply_markup=None
        )
        user_step[cid] = 'budget_amount'

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'budget_amount')
    def budget_amount(message):
        cid = message.chat.id
        amount = CONVERT_NUMBER(message.text.strip())
        if amount.isdigit() and int(amount) > 0:
            budget_data_add[cid]['amount'] = amount
        else:
            bot.send_message(cid, TEXTS['budget_invalid_number'])
            return
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton(
                TEXTS['month_farvardin'], callback_data='budget_month_1'),
            InlineKeyboardButton(
                TEXTS['month_ordibehesht'], callback_data='budget_month_2'),
            InlineKeyboardButton(
                TEXTS['month_khordad'], callback_data='budget_month_3'),
        )

        markup.add(
            InlineKeyboardButton(TEXTS['month_tir'],
                                 callback_data='budget_month_4'),
            InlineKeyboardButton(
                TEXTS['month_mordad'], callback_data='budget_month_5'),
            InlineKeyboardButton(
                TEXTS['month_shahrivar'], callback_data='budget_month_6'),
        )

        markup.add(
            InlineKeyboardButton(
                TEXTS['month_mehr'], callback_data='budget_month_7'),
            InlineKeyboardButton(
                TEXTS['month_aban'], callback_data='budget_month_8'),
            InlineKeyboardButton(
                TEXTS['month_azar'], callback_data='budget_month_9'),
        )

        markup.add(
            InlineKeyboardButton(TEXTS['month_dey'],
                                 callback_data='budget_month_10'),
            InlineKeyboardButton(
                TEXTS['month_bahman'], callback_data='budget_month_11'),
            InlineKeyboardButton(
                TEXTS['month_esfand'], callback_data='budget_month_12')
        )
        messages = bot.send_message(
            cid, TEXTS['budget_month_prompt'], reply_markup=markup)
        budgets_edit_message_id[cid] = messages.message_id

    @bot.callback_query_handler(func=lambda call: call.data.startswith('budget_month'))
    def budget_date_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data
        username = call.from_user.username or f'user_{call.from_user.id}'
        user = GET_USER(username)
        user_id = user[0]
        list_data = data.split('_')
        data_num = list_data[-1]
        month = budget_data_add[cid]['budget_date'] = data_num
        month = int(month)
        cat_id = budget_data_add[cid]['cat_id']
        amount = budget_data_add[cid]['amount']
        today = jdatetime.date.today()
        year = today.year
        if month < today.month:
            bot.answer_callback_query(
                call_id,
                TEXTS['budget_past_month_alert'],
                show_alert=True
            )
            return
        budgets = DQL.SELECT_BUDGETS_month(user_id, month, year)
        budget_found = False

        for i in budgets:
            if i[2] == cat_id and i[4] == month and i[5] == year:
                DML.UPDATE_BUDGETS(i[0], user_id, amount)
                budget_found = True
                break

        if budget_found:
            bot.send_message(cid, TEXTS['budget_previous_updated'])
            logging.info("Previous budget updated")
        else:
            DML.INSERT_BUDGET(user_id, cat_id, amount, month, year)
            bot.send_message(cid, TEXTS['budget_created'])
            logging.info("New budget created")
        bot.edit_message_reply_markup(
            cid,
            budgets_edit_message_id[cid],
            reply_markup=None
        )

        bot.answer_callback_query(call_id, TEXTS['request_registered'])

        user_step.pop(cid, None)
        budget_data_add.pop(cid, None)
        budgets_edit_message_id.pop(cid, None)
