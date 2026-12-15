import sqlite3


class Database:
    def __init__(self, path):
        self.path = path
        self.init_db()

    def connect(self):
        return sqlite3.connect(self.path)

    def init_db(self):
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS alarms (
                    chat_id INTEGER NOT NULL,
                    category TEXT NOT NULL,
                    interval_minutes INTEGER NOT NULL,
                    PRIMARY KEY (chat_id, category)
                )
                """
            )

    def set_alarm(self, chat_id, category, interval_minutes):
        with self.connect() as conn:
            conn.execute(
                "INSERT INTO alarms(chat_id, category, interval_minutes) VALUES (?, ?, ?) "
                "ON CONFLICT(chat_id, category) DO UPDATE SET interval_minutes=excluded.interval_minutes",
                (chat_id, category, interval_minutes),
            )

    def remove_alarm(self, chat_id, category):
        with self.connect() as conn:
            conn.execute("DELETE FROM alarms WHERE chat_id=? AND category=?", (chat_id, category))

    def get_alarms(self, chat_id=None):
        query = "SELECT chat_id, category, interval_minutes FROM alarms"
        params = ()
        if chat_id is not None:
            query += " WHERE chat_id=?"
            params = (chat_id,)
        with self.connect() as conn:
            return conn.execute(query, params).fetchall()
