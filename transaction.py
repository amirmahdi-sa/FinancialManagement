from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import DML
import DQL
import jdatetime
import logging
from text import TEXTS
transaction_data = {}
transaction_data_income = {}
transaction_data_edit = {}


def CONVERT_NUMBER(number):
    return number.translate(
        str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
    )


def register_handlers(bot, user_step, transaction_edit_message_id, GET_USER, GET_CATEGORIES):

    @bot.callback_query_handler(func=lambda call: call.data in [
        'Recording_an_expense', 'cording_Income',
        'transaction_list', 'transaction_exit', 'transaction_delete', 'transaction_edit', 'transaction_add'])
    def transaction(call):
        call_id = call.id
        cid = call.message.chat.id
        username = call.from_user.username or f"user_{call.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]

        data = call.data
        if data == 'transaction_add':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])

            markup = InlineKeyboardMarkup()
            markup.add(
                InlineKeyboardButton(
                    TEXTS['transaction_add_expense'], callback_data='Recording_an_expense'),
                InlineKeyboardButton(
                    TEXTS['transaction_add_income'], callback_data='cording_Income')
            )
            markup.add(
                InlineKeyboardButton(
                    TEXTS['transaction_back'], callback_data='transaction_exit')
            )

            bot.edit_message_reply_markup(
                cid,
                transaction_edit_message_id[cid],
                reply_markup=markup
            )
        elif data == 'Recording_an_expense':
            transaction_data[cid] = {}
            bot.answer_callback_query(call_id, TEXTS['request_registered_dot'])
            bot.send_message(
                cid,
                TEXTS['transaction_expense_prompt']
            )
            user_step[cid] = 'transaction_name'

        elif data == 'cording_Income':
            transaction_data_income[cid] = {}
            bot.answer_callback_query(call_id, TEXTS['request_registered_dot'])
            bot.send_message(
                cid,
                TEXTS['transaction_income_prompt']
            )
            user_step[cid] = 'transaction_name_income'

        elif data == 'transaction_list':
            bot.answer_callback_query(call_id, TEXTS['request_registered_dot'])
            Transactions = DQL.SELECT_TRANSACTIONS(user_id)

            if len(Transactions) == 0:
                bot.send_message(cid, TEXTS['transaction_empty_list'])
            else:
                category = GET_CATEGORIES(user_id)

                text = TEXTS['transaction_list_title']
                count = 1
                for i in Transactions:
                    category_id = i[2]
                    amount = i[3]
                    transaction_type = i[4]
                    if transaction_type == 'Expense':
                        pool = TEXTS['transaction_type_expense']
                    else:
                        pool = TEXTS['transaction_type_income']

                    description = i[5]
                    sql_time = i[6]
                    transaction_date = jdatetime.date.fromgregorian(
                        date=sql_time
                    )
                    transaction_date = str(transaction_date)

                    date = transaction_date.split('-')

                    transaction_date = date[0] + \
                        '/' + date[1] + '/' + date[2]

                    if category_id is not None:
                        category_name = TEXTS['budget_unknown_category']
                        for j in category:
                            if j[0] == category_id:
                                category_name = j[1]
                                break

                        text += f"""{count}\n

                                    {TEXTS['transaction_amount_label'].format(amount=amount)}
                                    {TEXTS['transaction_type_label'].format(type=pool)}
                                    {TEXTS['transaction_category_label'].format(category=category_name)}
                                    {TEXTS['transaction_description_label'].format(description=description)}
                                    {TEXTS['transaction_date_label'].format(date=transaction_date)}
                                    {TEXTS['transaction_separator']}

                                    """
                    else:
                        text += f"""{count}\n

                                    {TEXTS['transaction_amount_label'].format(amount=amount)}
                                    {TEXTS['transaction_type_label'].format(type=pool)}
                                    {TEXTS['transaction_description_label'].format(description=description)}
                                    {TEXTS['transaction_date_label'].format(date=transaction_date)}
                                    {TEXTS['transaction_separator']}

                                    """
                    count += 1
                    if (int(count) - 1) % 5 == 0:
                        bot.send_message(cid, text)
                        text = ''

                if text:
                    bot.send_message(cid, text)

                bot.send_message(
                    cid,
                    TEXTS['transaction_total_count'].format(
                        count=len(Transactions))
                )

        elif data == 'transaction_delete':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            Transactions = DQL.SELECT_TRANSACTIONS(user_id)
            text = ''
            if not Transactions:
                bot.send_message(cid, TEXTS['transaction_no_delete'])
                return

            for count, i in enumerate(Transactions, start=1):
                text += (
                    TEXTS['transaction_number_label'].format(number=count) +
                    TEXTS['transaction_amount_label'].format(amount=i[3]) +
                    TEXTS['transaction_description_label'].format(
                        description=i[5])
                )
            user_step[cid] = 'transaction_delete'
            bot.send_message(
                cid,
                TEXTS['transaction_delete_prompt'].format(transactions=text)
            )
        elif data == 'transaction_edit':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            transaction_data_edit[cid] = {}
            Transactions = DQL.SELECT_TRANSACTIONS(user_id)
            text = ''
            if not Transactions:
                bot.send_message(cid, TEXTS['transaction_no_edit'])
                return

            for count, i in enumerate(Transactions, start=1):
                text += (
                    TEXTS['transaction_number_label'].format(number=count) +
                    TEXTS['transaction_amount_label'].format(amount=i[3]) +
                    TEXTS['transaction_description_label'].format(
                        description=i[5])
                )
            user_step[cid] = 'transaction_edit'
            bot.send_message(
                cid,
                TEXTS['transaction_edit_prompt'].format(transactions=text)
            )
        elif data == 'transaction_exit':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            markup = InlineKeyboardMarkup()
            markup.add(
                InlineKeyboardButton(TEXTS['transaction_add'],
                                     callback_data='transaction_add'),
                InlineKeyboardButton(TEXTS['transaction_list_button'],
                                     callback_data='transaction_list')
            )

            markup.add(
                InlineKeyboardButton(TEXTS['transaction_edit'],
                                     callback_data='transaction_edit'),
                InlineKeyboardButton(TEXTS['transaction_delete'],
                                     callback_data='transaction_delete')
            )
            bot.edit_message_reply_markup(
                cid,
                transaction_edit_message_id[cid],
                reply_markup=markup
            )

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_edit')
    def transaction_edit(message):
        cid = message.chat.id
        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]
        number = CONVERT_NUMBER(message.text.strip())
        Transactions = DQL.SELECT_TRANSACTIONS(user_id)
        if number.isdigit():
            if int(number) < 1 or int(number) > len(Transactions):
                bot.send_message(cid, TEXTS['transaction_invalid_input'])
                return
            transaction_data_edit[cid]['number'] = number
            bot.send_message(cid, TEXTS['transaction_new_amount_prompt'])
            user_step[cid] = 'transaction_new_pool'

        else:
            bot.send_message(cid, TEXTS['transaction_invalid_input_space'])
            return

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_new_pool')
    def transaction_new_pool(message):
        cid = message.chat.id
        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]
        new_amount = CONVERT_NUMBER(message.text.strip())
        if new_amount.isdigit() and int(new_amount) > 0:
            Transactions = DQL.SELECT_TRANSACTIONS(user_id)
            number = transaction_data_edit[cid]['number']
            if int(number) < 1 or int(number) > len(Transactions):
                bot.send_message(cid, TEXTS['transaction_invalid_input_space'])
                return

            transaction_id = Transactions[int(number) - 1][0]

            DML.UPDATE_TRANSACTION(transaction_id, user_id, new_amount)
            logging.info("Transaction updated")
            bot.send_message(cid, TEXTS['transaction_edit_success'])
        else:
            bot.send_message(cid, TEXTS['transaction_invalid_input_space'])
            return
        transaction_data_edit.pop(cid, None)
        user_step.pop(cid, None)

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_delete')
    def transaction_delete(message):
        cid = message.chat.id
        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]
        number = CONVERT_NUMBER(message.text.strip())
        Transactions = DQL.SELECT_TRANSACTIONS(user_id)

        if number.isdigit():

            if int(number) < 1 or int(number) > len(Transactions):
                bot.send_message(cid, TEXTS['transaction_invalid_input_space'])
                return

            transaction_id = Transactions[int(number) - 1][0]

            DML.DELETE_TRANSACTION(transaction_id, user_id)
            logging.info("Transaction deleted")
            bot.send_message(cid, TEXTS['transaction_delete_success'])

        elif number == TEXTS['transaction_delete_all_command']:
            DML.DELETE_ALL_TRANSACTIONS(user_id)
            logging.info("All transactions deleted")
            bot.send_message(cid, TEXTS['transaction_delete_all_success'])

        else:
            bot.send_message(cid, TEXTS['transaction_invalid_input_space'])
            return
        user_step.pop(cid, None)

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_name_income')
    def transaction_add_incom(message):
        cid = message.chat.id
        Amount_income = CONVERT_NUMBER(message.text.strip())

        if len(Amount_income) == 0:
            bot.send_message(cid, TEXTS['transaction_empty_amount'])
            return

        if Amount_income.isdigit() and int(Amount_income) > 0:
            transaction_data_income[cid]['amount'] = Amount_income
            transaction_data_income[cid]['type'] = 'Income'
        else:
            bot.send_message(cid, TEXTS['transaction_invalid_number'])
            return

        user_step[cid] = 'transaction_description_income'
        bot.send_message(cid, TEXTS['transaction_description_prompt'])

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_description_income')
    def transaction_income(message):
        cid = message.chat.id

        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]

        Expense_description = message.text.strip()
        transaction_data_income[cid]['description'] = Expense_description

        amount = transaction_data_income[cid]['amount']
        type = transaction_data_income[cid]['type']
        desc = transaction_data_income[cid]['description']

        category_id = None

        DML.INSERT_TRANSACTION(user_id, category_id, amount, type, desc)
        logging.info("Income transaction added")

        bot.send_message(
            cid,
            TEXTS['transaction_income_success'].format(
                amount=amount,
                description=desc
            )
        )

        transaction_data_income.pop(cid, None)
        user_step.pop(cid, None)

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_name')
    def transaction_add(message):
        cid = message.chat.id
        Amount_Expense = CONVERT_NUMBER(message.text.strip())

        if len(Amount_Expense) == 0:
            bot.send_message(cid, TEXTS['transaction_empty_amount'])
            return

        if Amount_Expense.isdigit() and int(Amount_Expense) > 0:
            transaction_data[cid]['amount'] = Amount_Expense
            transaction_data[cid]['type'] = 'Expense'
        else:
            bot.send_message(cid, TEXTS['transaction_invalid_number'])
            return

        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]

        categories = GET_CATEGORIES(user_id)
        markup = InlineKeyboardMarkup()
        if len(categories) == 0:
            bot.send_message(cid, TEXTS['transaction_no_categories'])
            user_step.pop(cid, None)
            return

        for i in categories:
            markup.add(
                InlineKeyboardButton(
                    f'{i[1]}',
                    callback_data=f'transaction_category_{i[0]}_{i[1]}'
                )
            )

        bot.send_message(
            cid,
            TEXTS['transaction_category_prompt'],
            reply_markup=markup
        )

    @bot.callback_query_handler(func=lambda call: call.data.startswith('transaction_category_'))
    def select_category(call):
        call_id = call.id
        cid = call.message.chat.id

        bot.answer_callback_query(call_id, TEXTS['request_registered'])
        category_id = int(call.data.split('_')[2])
        category_name = '_'.join(call.data.split('_')[3:])

        transaction_data[cid]['category_id'] = category_id
        transaction_data[cid]['category_name'] = category_name

        user_step[cid] = 'transaction_description_expens'

        bot.send_message(cid, TEXTS['transaction_description_prompt'])

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'transaction_description_expens')
    def transaction_explan_expense(message):
        cid = message.chat.id

        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]

        Expense_description = message.text.strip()
        transaction_data[cid]['description'] = Expense_description

        amount = transaction_data[cid]['amount']
        type = transaction_data[cid]['type']
        desc = transaction_data[cid]['description']
        cat_id = transaction_data[cid]['category_id']

        DML.INSERT_TRANSACTION(int(user_id), int(cat_id), amount, type, desc)
        logging.info("Expense transaction added")

        bot.send_message(
            cid,
            TEXTS['transaction_expense_success'].format(
                amount=amount,
                category=transaction_data[cid]['category_name'],
                description=desc
            )
        )

        transaction_data.pop(cid, None)
        user_step.pop(cid, None)
