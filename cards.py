from database import DB_PATH, db_connection
import sqlite3

def card_reader():
    card_uid = "AA"
    return card_uid

def get_balance(card_uid):
    with db_connection() as connection:
        cursor = connection.execute("""
            SELECT * FROM cards
            WHERE card_uid == ?
            """, (card_uid,))
        result = cursor.fetchone()
    return result

def add_credits(card_uid):
    with db_connection() as connection:
        cursor = connection.execute("""
            UPDATE cards
            SET balance = balance + 2
            WHERE card_uid == ?
            """, (card_uid,))
    return cursor.rowcount == 1

def reset_card(card_uid):
    with db_connection() as connection:
        cursor = connection.execute("""
            UPDATE cards
            SET balance = 0
            WHERE card_uid == ?
            """, (card_uid,))
    return cursor.rowcount == 1

def use_credit(card_uid):
    with db_connection() as connection:
        cursor = connection.execute("""
        UPDATE cards
        SET balance = balance - 1
        WHERE card_uid == ?
        AND balance > 0
        """, (card_uid,))
    return cursor.rowcount == 1
