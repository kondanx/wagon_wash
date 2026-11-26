"""
SQLite database module.
Manages table creation, saves wash records, and retrieves historical data.
"""

import sqlite3

connection = sqlite3.connect("user.db")
cursor = connection.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE
        )
    """)