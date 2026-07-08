import sqlite3
from app.config import Config


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(Config.DATABASE)
        self.cursor = self.conn.cursor()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            store TEXT,
            model TEXT,
            pincode TEXT,
            available INTEGER,
            price TEXT,
            updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def close(self):
        self.conn.close()