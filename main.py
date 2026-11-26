from database import *
import sqlite3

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

def menu(card_uid):
    print("1.Check balance")
    print("2.Add credits")
    print("3.Use credit")
    print("4.Reset card")
    print("5.Exit")

    choice = input()
    if choice == "1":
        result = get_balance(card_uid)
        if result is not None:
            print(f"Card uid: {result[0]} Balance: {result[1]}")
        else:
            print("Card was not found")
    elif choice == "2":
        result = add_credits(card_uid)
        if result:
            print("Top up 2 credits")
        else:
            print("Card was not found")
    elif choice == "3":
        result = use_credit(card_uid)
        if result:
            print("Credit deducted successfully")
        else:
            print("Card not found or insufficient credits")
    elif choice == "4":
        result = reset_card(card_uid)
        if result:
            print("Card balance reset successfully")
        else:
            print("Card was not found")
    elif choice == "5":
        return False
    else:
        print("Wrong number")
    return True


def main():
    print("Starting LaundryOS...")
    try:
         init_database()
    except sqlite3.Error as db_error:
        print(f"Database initialization error occured: {db_error}")
        return

    while True:
        try:
            card_uid = card_reader()
            running = menu(card_uid)
            if not running:
                break
        except sqlite3.OperationalError as error:
            print(f"Database error: {error}")
        except RuntimeError as run:
            print(f"Caught runtime error: {run}")

if __name__ == "__main__":
    main()
