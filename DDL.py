import mysql.connector
from Config1 import *
import logging


def CREATE_DATABASE():
    conn = mysql.connector.connect(**db_server_config)

    cur = conn.cursor()

    cur.execute("CREATE DATABASE %s" % database_name)
    cur.close()
    conn.close()
    logging.info("Database created")


def CREATE_TABLE_USERS():
    conn = mysql.connector.connect(**db_config)

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Users(
            `id`            INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
            `name`          VARCHAR(100) NOT NULL,
            `username`      VARCHAR(100) NOT NULL UNIQUE,
            `registration_date`          DATE NOT NULL DEFAULT (CURRENT_DATE)
        );
    """)

    conn.commit()
    cur.close()
    conn.close()
    logging.info("Users table created")


def CREATE_TABLE_CATEGORIES():
    conn = mysql.connector.connect(**db_config)

    cur = conn.cursor()

    cur.execute("""
       CREATE TABLE IF NOT EXISTS Categories(
            `id`                INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
            `name`              VARCHAR(100) NOT NULL,
            `user_id`           INT UNSIGNED NOT NULL,
            FOREIGN KEY (`user_id`) REFERENCES Users(`id`)
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    logging.info("Categories table created")


def CREATE_TABLE_TRANSACTIONS():
    conn = mysql.connector.connect(**db_config)

    cur = conn.cursor()

    cur.execute("""
       CREATE TABLE IF NOT EXISTS Transactions (
            `id`                INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
            `user_id`           INT UNSIGNED NOT NULL,
            `category_id`       INT UNSIGNED  NULL,
            `amount`            DECIMAL(15,2) NOT NULL,
            `transaction_type`  ENUM('Income', 'Expense') NOT NULL,
            `description`       VARCHAR(255),
            `transaction_date`  DATE NOT NULL DEFAULT (CURRENT_DATE),
            FOREIGN KEY (`user_id`) REFERENCES Users(`id`),
            FOREIGN KEY (`category_id`) REFERENCES Categories(`id`)
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    logging.info("Transactions table created")


def CREATE_TABLE_BUDGETS():
    conn = mysql.connector.connect(**db_config)

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Budgets (
            `id`                INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
            `user_id`           INT UNSIGNED NOT NULL,
            `category_id`       INT UNSIGNED NOT NULL,
            `amount`            DECIMAL(15,2) NOT NULL,
            `month`             TINYINT UNSIGNED NOT NULL,
            `year`              SMALLINT UNSIGNED NOT NULL,
            FOREIGN KEY (`user_id`) REFERENCES Users(`id`),
            FOREIGN KEY (`category_id`) REFERENCES Categories(`id`)
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    logging.info("Budgets table created")


if __name__ == '__main__':
    CREATE_TABLE_USERS()
    CREATE_TABLE_CATEGORIES()
    CREATE_TABLE_TRANSACTIONS()
    CREATE_TABLE_BUDGETS()
