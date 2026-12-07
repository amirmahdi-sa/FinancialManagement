import mysql.connector
from Config1 import *
import jdatetime
import logging


def SELECT_USER(username):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM Users
        WHERE username = %s
    """, (username,))

    result = cur.fetchone()

    cur.close()
    conn.close()
    logging.info("User selected")
    return result


def SELECT_CATEGORIES(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM Categories
        WHERE user_id = %s
    """, (user_id,))

    result = cur.fetchall()

    cur.close()
    conn.close()
    logging.info("Categories selected")
    return result


def SELECT_TRANSACTIONS(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM Transactions
        WHERE user_id = %s
        ORDER BY transaction_date DESC, id DESC
    """, (user_id,))

    result = cur.fetchall()
    cur.close()
    conn.close()
    logging.info("Transactions selected")
    return result


def SELECT_BUDGETS_month(user_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM Budgets
        WHERE user_id = %s AND month = %s AND year = %s
    """, (user_id, month, year))

    result = cur.fetchall()

    cur.close()
    conn.close()
    logging.info("Monthly budgets selected")
    return result


def SELECT_BUDGETS_all(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM Budgets
        WHERE user_id = %s
    """, (user_id,))

    result = cur.fetchall()

    cur.close()
    conn.close()
    logging.info("All budgets selected")
    return result


def SELECT_EXPENSES_BY_CATEGORY_report(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cur.execute("""
                SELECT category_id ,SUM(amount)
                FROM Transactions
                WHERE user_id = %s
                AND transaction_type = 'Expense'
                GROUP BY category_id
                ORDER BY SUM(amount) DESC;
            """, (user_id,))

    result = cur.fetchall()

    cur.close()
    conn.close()
    logging.info("Expense report by category selected")
    return result


def SELECT_amount_EXPENSE_report(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cur.execute("""
            SELECT SUM(amount)
            FROM Transactions
            WHERE user_id = %s
            AND transaction_type = 'Expense'
        """, (user_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()
    logging.info("Total expenses selected")
    return result[0] if result[0] is not None else 0


def SELECT_amount_Income_report(user_id):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cur.execute("""
            SELECT SUM(amount)
            FROM Transactions
            WHERE user_id = %s
            AND transaction_type = 'Income'
        """, (user_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()
    logging.info("Total income selected")
    return result[0] if result[0] is not None else 0


def SELECT_EXPENSES_BY_CATEGORY_report_month(user_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    start_date = jdatetime.date(year, month, 1).togregorian()

    if month == 12:
        end_date = jdatetime.date(year + 1, 1, 1).togregorian()
    else:
        end_date = jdatetime.date(year, month + 1, 1).togregorian()
    cur.execute("""
                SELECT category_id ,SUM(amount)
                FROM Transactions
                WHERE user_id = %s
                AND transaction_type = 'Expense'
                AND transaction_date >= %s
                AND transaction_date < %s
                GROUP BY category_id
                ORDER BY SUM(amount) DESC;
            """, (user_id, start_date, end_date))

    result = cur.fetchall()

    cur.close()
    conn.close()
    logging.info("Monthly expenses by category selected")
    return result


def SELECT_amount_EXPENSE_report_month(user_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    start_date = jdatetime.date(year, month, 1).togregorian()

    if month == 12:
        end_date = jdatetime.date(year + 1, 1, 1).togregorian()
    else:
        end_date = jdatetime.date(year, month + 1, 1).togregorian()
    cur.execute("""
             SELECT SUM(amount)
                    FROM Transactions
                    WHERE user_id = %s
                    AND transaction_type = 'Expense'
                    AND transaction_date >= %s
                    AND transaction_date < %s
                """, (user_id, start_date, end_date))
    result = cur.fetchone()
    cur.close()
    conn.close()
    logging.info("Monthly expenses selected")
    return result[0] if result[0] is not None else 0


def SELECT_amount_Income_report_month(user_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    start_date = jdatetime.date(year, month, 1).togregorian()

    if month == 12:
        end_date = jdatetime.date(year + 1, 1, 1).togregorian()
    else:
        end_date = jdatetime.date(year, month + 1, 1).togregorian()
    cur.execute("""
             SELECT SUM(amount)
                    FROM Transactions
                    WHERE user_id = %s
                    AND transaction_type = 'Income'
                    AND transaction_date >= %s
                    AND transaction_date < %s
                """, (user_id, start_date, end_date))

    result = cur.fetchone()

    cur.close()
    conn.close()
    logging.info("Monthly income selected")
    return result[0] if result[0] is not None else 0


def SELECT_CATEGORY_EXPENSE(user_id, category_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    start_date = jdatetime.date(year, month, 1).togregorian()

    if month == 12:
        end_date = jdatetime.date(year + 1, 1, 1).togregorian()
    else:
        end_date = jdatetime.date(year, month + 1, 1).togregorian()

    cur.execute("""
        SELECT SUM(amount)
        FROM Transactions
        WHERE user_id = %s
        AND category_id = %s
        AND transaction_type = 'Expense'
        AND transaction_date >= %s
        AND transaction_date < %s
    """, (user_id, category_id, start_date, end_date))

    result = cur.fetchone()

    cur.close()
    conn.close()
    logging.info("Category expenses selected")
    return result[0] if result[0] is not None else 0


