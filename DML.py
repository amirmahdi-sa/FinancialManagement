import mysql.connector
from Config1 import *
import logging


def INSERT_USER(name, username):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Users (name, username)
        VALUES (%s, %s)
    """, (name, username))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("User inserted")


def UPDATE_USER(user_id, name, username):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        UPDATE Users
        SET name = %s, username = %s
        WHERE id = %s
    """, (name, username, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("User updated")


def INSERT_CATEGORY(name, user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Categories (name, user_id)
        VALUES (%s, %s)
    """, (name, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Category inserted")


def UPDATE_CATEGORY(category_id, user_id, new_name):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        UPDATE Categories
        SET name = %s
        WHERE id = %s AND user_id = %s
    """, (new_name, category_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Category updated")


def DELETE_CATEGORY(category_id, user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
            DELETE FROM Categories
            WHERE id = %s AND user_id = %s
        """, (category_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Category deleted")


def INSERT_TRANSACTION(
    user_id, category_id, amount,
    transaction_type, description
):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Transactions
            (user_id, category_id, amount, transaction_type,
             description)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        user_id, category_id, amount,
        transaction_type, description
    ))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Transaction inserted")


def UPDATE_TRANSACTION(transaction_id, user_id, amount):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        UPDATE Transactions
        SET amount = %s
        WHERE id = %s AND user_id = %s
    """, (amount, transaction_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Transaction updated")


def DELETE_TRANSACTION(transaction_id, user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM Transactions
        WHERE id = %s AND user_id = %s
    """, (transaction_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Transaction deleted")


def DELETE_ALL_TRANSACTIONS(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM Transactions
        WHERE user_id = %s
    """, (user_id,))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("All transactions deleted")


def INSERT_BUDGET(user_id, category_id, amount, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Budgets
            (user_id, category_id, amount, month, year)
        VALUES (%s, %s, %s, %s, %s)
    """, (user_id, category_id, amount, month, year))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Budget inserted")


def UPDATE_BUDGETS(budget_id, user_id, amount):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        UPDATE BUDGETS
        SET amount = %s
        WHERE id = %s AND user_id = %s
    """, (amount, budget_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Budget updated")


def DELETE_BUDGETS(budget_id, user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM BUDGETS
        WHERE id = %s AND user_id = %s
    """, (budget_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Budget deleted")


