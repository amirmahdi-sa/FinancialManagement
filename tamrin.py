def SELECT_EXPENSES_BY_CATEGORY_report_month(user_id, month, year):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()

    start_date = jdatetime.date(year, month, 1)
    if month == 12:
        jdatetime.date(year+1, 1, 1)
    end_date = jdatetime.date(year, month+1, 1)

    cur.execute("""
        SELECT category_id, SUM(amount)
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
