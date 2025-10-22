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
            full_name TEXT NOT NULL,
            group_number TEXT,
            birth_date TEXT,
            address TEXT,
            real_average REAL,
            desired_average REAL
        )
        """)
        self.conn.commit()

    def insert_student(self, full_name, group_number, birth_date, address, real_avg, desired_avg):
        self.cursor.execute("""
            INSERT INTO students (full_name, group_number, birth_date, address, real_average, desired_average)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (full_name, group_number, birth_date, address, real_avg, desired_avg))
        self.conn.commit()

    def update_student(self, student_id, real_avg, desired_avg):
        self.cursor.execute("""
            UPDATE students 
            SET real_average = ?, desired_average = ?
            WHERE id = ?
        """, (real_avg, desired_avg, student_id))
        self.conn.commit()

    def delete_student(self, student_id):
        self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()

    def show_all(self):
        self.cursor.execute("SELECT * FROM students")
        for row in self.cursor.fetchall():
            print(row)

    def close(self):
        self.conn.close()
