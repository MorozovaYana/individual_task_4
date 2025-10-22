import sqlite3

class StudentDB:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pib TEXT NOT NULL,
            group_number TEXT,
            birth_date TEXT,
            address TEXT,
            real_average REAL,
            desired_average REAL
        )
        """)
        self.conn.commit()

    def close(self):
        self.conn.close()

