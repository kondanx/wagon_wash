"""
SQLite database module.
Manages table creation, saves wash records, and retrieves historical data.
"""
# Imports
import sqlite3
from pathlib import Path
from contextlib import closing

# Argon
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

# Path to database files.
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "wash.db"

def connect_db():
    """Connects to a SQLite database."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = on")

    return connection

def initialize_db():
    """Initializes the database."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with closing(connect_db()) as connection:
        with connection:

            connection.execute(
            """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    login TEXT NOT NULL UNIQUE,
                    first_name TEXT NOT NULL,
                    last_name TEXT,
                    password INTEGER NOT NULL
                )
            """)

def create_user(login, first_name, last_name, password):
    hashed_password = ph.hash(password)
    with closing(connect_db()) as connection:
            with connection:
                connection.execute("INSERT INTO users (login, first_name, last_name, password) VALUES(?, ?, ?, ?)", (login, first_name, last_name, hashed_password))

def return_user_login(login):
     with closing(connect_db()) as connection:
          with connection:
               cursor = connection.execute("SELECT login from users WHERE login = ?", (login, ))
               row = cursor.fetchone()
               return row[0] if row else 0

def return_user_password(login):
    with closing(connect_db()) as connection:
        with connection:
            cursor = connection.execute("SELECT password from users WHERE login = ?", (login, ))
            row = cursor.fetchone()
            return row[0] if row else None

def return_user_first_name(login):
    with closing(connect_db()) as connection:
            with connection:
                cursor = connection.execute("SELECT first_name from users WHERE login = ?", (login, ))
                row = cursor.fetchone()
                return row[0] if row else None

def return_user_last_name(login):
    with closing(connect_db()) as connection:
            with connection:
                cursor = connection.execute("SELECT last_name from users WHERE login = ?", (login, ))
                row = cursor.fetchone()
                return row[0] if row else None

def check_password(stored_hash, user_password):
     if not stored_hash:
          return False
     try:
          return ph.verify(stored_hash, user_password)
     except VerifyMismatchError:
          return False