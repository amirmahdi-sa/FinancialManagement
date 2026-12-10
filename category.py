from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import DML
import DQL
import logging
from text import TEXTS
category_edit_id = {}
cat_edit_status = {}
cat_delete_status = {}
category_delete_message_id = {}
category_edit_message_id = {}


def GET_USER(username):
    user = DQL.SELECT_USER(username)
    return user


def GET_CATEGORIES(user_id):
    category = DQL.SELECT_CATEGORIES(user_id)
    return category


def category(bot, user_step):
    @bot.callback_query_handler(func=lambda call: call.data.startswith('category_'))
    def category_handler(call):
        call_id = call.id
        cid = call.message.chat.id
        mid = call.message.message_id
        data = call.data

        if data == 'category_add':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            bot.send_message(cid, TEXTS['category_add_prompt'])
            user_step[cid] = 'category_name'
        elif data == 'category_list':
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            username = call.from_user.username or f"user_{call.from_user.id}"
            user = GET_USER(username)
            user_id = user[0]

            category = GET_CATEGORIES(user_id)

            if len(category) == 0:
                bot.send_message(cid, TEXTS['category_empty_list'])
            else:
                text = TEXTS['category_list_title']
                text += TEXTS['category_list_separator_top']
                i = 1
                for category_row in category:
                    text += f'{i} {category_row[1]}\n\n'
                    i += 1
                text += TEXTS['category_list_separator_bottom']
                text += TEXTS['category_total_count'].format(
                    count=len(category))
                bot.send_message(cid, text, parse_mode='MarkdownV2')

        elif data == 'category_edit':
            cat_edit_status[cid] = True
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            username = call.from_user.username or f"user_{call.from_user.id}"
            user = GET_USER(username)
            user_id = user[0]
            categories = GET_CATEGORIES(user_id)
            markup = InlineKeyboardMarkup()
            if len(categories) == 0:
                bot.send_message(cid, TEXTS['category_no_edit'])
                cat_edit_status.pop(cid)
                return
            for i in categories:
                markup.add(InlineKeyboardButton(
                    f'{i[1]}', callback_data=f'category_edit_{i[0]}'))
            sent_msg_edit = bot.send_message(
                cid, TEXTS['category_edit_prompt'], reply_markup=markup)
            category_edit_message_id[cid] = sent_msg_edit.message_id

        elif cat_edit_status.get(cid) == True:
            username = call.from_user.username or f"user_{call.from_user.id}"
            user = GET_USER(username)
            user_id = user[0]
            categories = GET_CATEGORIES(user_id)
            for i in categories:
                back_data = f'category_edit_{i[0]}'
                if (data) == back_data:
                    bot.answer_callback_query(
                        call_id, TEXTS['request_registered'])
                    bot.send_message(cid, TEXTS['category_new_name_prompt'])
                    category_edit_id[cid] = data
                    user_step[cid] = 'category_edit'
                    cat_edit_status.pop(cid)
                    break

        elif data == 'category_delete':
            cat_delete_status[cid] = True
            bot.answer_callback_query(call_id, TEXTS['request_registered'])
            username = call.from_user.username or f"user_{call.from_user.id}"
            user = GET_USER(username)
            user_id = user[0]
            categories = GET_CATEGORIES(user_id)
            markup = InlineKeyboardMarkup()
            if len(categories) == 0:
                bot.send_message(cid, TEXTS['category_no_delete'])
                cat_delete_status.pop(cid)
                return
            for i in categories:
                markup.add(InlineKeyboardButton(
                    f'{i[1]}', callback_data=f'category_delete_{i[0]}'))
            sent_msg_delete = bot.send_message(
                cid, TEXTS['category_delete_prompt'], reply_markup=markup)
            category_delete_message_id[cid] = sent_msg_delete.message_id

        elif cat_delete_status.get(cid) == True:
            username = call.from_user.username or f"user_{call.from_user.id}"
            user = GET_USER(username)
            user_id = user[0]
            categories = GET_CATEGORIES(user_id)
            for i in categories:
                back_data = f'category_delete_{i[0]}'
                if (data) == back_data:
                    back_data = back_data.split('_')
                    name = i[1]
                    cat_id = i[0]
                    bot.answer_callback_query(
                        call_id, TEXTS['request_registered'])
                    bot.send_message(
                        cid, TEXTS['category_delete_success'].format(name=name))
                    DML.DELETE_CATEGORY(cat_id, user_id)
                    logging.info("Category deleted")
                    bot.edit_message_reply_markup(
                        cid,
                        category_delete_message_id[cid],
                        reply_markup=None
                    )

                    cat_delete_status.pop(cid)
                    break

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'category_edit')
    def category_edit_handler(message):
        cid = message.chat.id
        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        cat_name = message.text.strip()
        if len(cat_name) == 0:
            bot.send_message(cid, TEXTS['category_edit_empty_name'])
            return
        cat_id = category_edit_id[cid]
        cat_id = cat_id.split('_')
        catid = int(cat_id[2])
        categories = GET_CATEGORIES(user[0])
        for i in categories:
            if cat_name == i[1]:
                bot.send_message(
                    cid,
                    TEXTS['category_duplicate_name'].format(name=cat_name)
                )
                return

        DML.UPDATE_CATEGORY(catid, user[0], cat_name)
        logging.info("Category updated")
        bot.send_message(cid, TEXTS['category_edit_success'])
        user_step.pop(cid)
        bot.edit_message_reply_markup(
            cid,
            category_edit_message_id[cid],
            reply_markup=None
        )

        category_edit_id.pop(cid)

    @bot.message_handler(func=lambda message: user_step.get(message.chat.id) == 'category_name')
    def category_name_handler(message):
        cid = message.chat.id
        username = message.from_user.username or f"user_{message.from_user.id}"
        user = GET_USER(username)
        user_id = user[0]
        cat_name = message.text.strip()
        category = GET_CATEGORIES(user_id)
        if len(cat_name) == 0:
            bot.send_message(cid, TEXTS['category_add_empty_name'])
            return
        else:
            if len(category) != 0:
                for category_name in category:
                    if cat_name == category_name[1]:
                        bot.send_message(
                            cid,
                            TEXTS['category_duplicate_name'].format(
                                name=cat_name)
                        )
                        user_step.pop(cid)
                        break
                else:
                    bot.send_message(
                        cid,
                        TEXTS['category_created'].format(name=cat_name)
                    )
                    DML.INSERT_CATEGORY(cat_name, user_id)
                    logging.info("Category created")
                    user_step.pop(cid)
            else:
                bot.send_message(
                    cid,
                    TEXTS['category_created'].format(name=cat_name)
                )
                DML.INSERT_CATEGORY(cat_name, user_id)
                user_step.pop(cid)
