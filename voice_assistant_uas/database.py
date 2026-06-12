import sqlite3


class Database:

    def __init__(self, path="voice_assistant.db"):
        self.conn = sqlite3.connect(path)
        self._create_tables()

    def _create_tables(self):
        cur = self.conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            text TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def save_message(self, role, text):
        cur = self.conn.cursor()

        cur.execute(
            "INSERT INTO messages (role, text) VALUES (?, ?)",
            (role, text)
        )

        self.conn.commit()

    def close(self):
        self.conn.close()