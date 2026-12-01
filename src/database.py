"""
SQLite database module.
Manages table creation, saves wash records, and retrieves historical data.
"""

import sqlite3
from pathlib import Path
from contextlib import closing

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

            # ROLES TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS roles(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role_name TEXT NOT NULL UNIQUE
                )
            """)


            # BRANCHES TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS branches(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    branch_name TEXT NOT NULL UNIQUE,
                    branch_address TEXT NOT NULL UNIQUE
                )
            """)


            # EMPLOYEES TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS employees(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    middle_name TEXT,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    role_id INTEGER NOT NULL
                        CHECK (role_id IN (1, 2, 3)),
                    branch_id INTEGER NOT NULL,
                    is_active BOOLEAN NOT NULL DEFAULT TRUE,
                    
                    FOREIGN KEY (role_id)
                        REFERENCES roles(id),
                    FOREIGN KEY (branch_id)
                        REFERENCES branches(id)
                )
            """)


            # WAGONS TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS wagons(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    wagon_number INTEGER NOT NULL UNIQUE
                )
            """)


            # TRAINS TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS trains(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    train_number INTEGER NOT NULL UNIQUE
                )
            """)


            # WAGONS_HISTORY TABLE (stores the history of train consists)
            # Need to finish implementing `added_at` and `removed_at`.
            connection.execute("""
                CREATE TABLE IF NOT EXISTS wagons_history(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    train_id INTEGER NOT NULL,
                    wagon_id INTEGER NOT NULL,
                    added_at TEXT NOT NULL,
                    removed_at TEXT,
                    
                    FOREIGN KEY (train_id)
                        REFERENCES trains(id),
                    FOREIGN KEY (wagon_id)
                        REFERENCES wagons(id)
                )
            """)


            # WASH_SESSIONS TABLE
            connection.execute("""
                CREATE TABLE IF NOT EXISTS wash_sessions(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_uuid INTEGER NOT NULL UNIQUE,
                    device_id INTEGER NOT NULL,
                    wagon_id INTEGER NOT NULL,
                    employee_id INTEGER NOT NULL,
                    branch_id INTEGER NOT NULL,
                    started_at TEXT NOT NULL,
                    finished_at TEXT NOT NULL,
                    duration_seconds INTEGER NOT NULL
                        CHECK (duration_seconds >= 0),
                    synced BOOLEAN NOT NULL DEFAULT FALSE,
                    
                    FOREIGN KEY (wagon_id)
                        REFERENCES wagons(id),
                    FOREIGN KEY (branch_id)
                        REFERENCES branches(id),
                    FOREIGN KEY (employee_id)
                        REFERENCES employees(id)
                )
            """)