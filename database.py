import sqlite3
from pathlib import Path
from contextlib import contextmanager


DB_PATH = Path(__file__).resolve().parent / "data" / "laundry.db"

@contextmanager
def db_connection(db_path=DB_PATH):
    connection = None
    try:
        connection = sqlite3.connect(db_path)
        with connection:
            yield connection
    finally:
        if connection is not None:
            connection.close()

def init_database(db_path=DB_PATH):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with db_connection(db_path) as connection:
        connection.execute("""
        CREATE TABLE IF NOT EXISTS cards (
            card_uid TEXT NOT NULL UNIQUE,
            balance INTEGER NOT NULL DEFAULT 0
                CHECK (balance >= 0)
        )
        """)

    print("Database initialized successfully!")
