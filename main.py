from database import init_database, DB_PATH, db_connection
import sqlite3
from cards import card_reader, get_balance, add_credits, reset_card, use_credit
from gui import *
import sys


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
    # print("Starting LaundryOS...")
    # try:
    #      init_database()
    # except sqlite3.Error as db_error:
    #     print(f"Database initialization error occured: {db_error}")
    #     return

    while True:
        try:
            # card_uid = card_reader()
            # running = menu(card_uid)
            # if not running:
            #     break
            app = QtWidgets.QApplication([])
            widget = MyWidget()
            widget.resize(800, 600)
            widget.show()
            sys.exit(app.exec())
            
        except sqlite3.OperationalError as error:
            print(f"Database error: {error}")
        except RuntimeError as run:
            print(f"Caught runtime error: {run}")

if __name__ == "__main__":
    main()
