from database import init_database, DB_PATH
import sqlite3
from contextlib import contextmanager

@contextmanager
def db_connection():
    connection = None
    try:
        connection = sqlite3.connect(DB_PATH)
        with connection:
            yield connection
    finally:
        if connection is not None:
            connection.close()



def card_reader():
    card_uid = "CC"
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



def main():
    print("Starting LaundryOS...")
    try:
        card_uid = card_reader()
        init_database()
        # card_data = get_balance(card_uid)
        # if card_data is not None:
        #     print(f"Card ID: {card_data[0]}; Balance: {card_data[1]}")
        # else:
        #     print("Card was not found")

        # add_credits(card_uid)
        # card_data = get_balance(card_uid)
        # if card_data is not None:
        #     print(f"Card ID: {card_data[0]}; Balance: {card_data[1]}")
        # else:
        #     print("Card was not found")

        result = use_credit(card_uid)
        if result:
            print("Bla bla bla")
        else:
            print("Be be be")

        # card_data = get_balance(card_uid)
        # if card_data is not None:
        #     print(f"Card ID: {card_data[0]}; Balance: {card_data[1]}")
        # else:
        #     print("Card was not found")

    except sqlite3.OperationalError as error:
        print(f"Database error: {error}")
    except RuntimeError as run:
        print(f"Caught runtime error: {run}")

if __name__ == "__main__":
    main()
