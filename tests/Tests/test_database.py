import unittest
import sqlite3
from database import get_connection
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  # Add the parent directory to sys.path so we can import modules

class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.conn = get_connection(':memory:')  # temporary test DB
        self.cursor = self.conn.cursor()

        self.cursor.execute('''
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )''')

    def tearDown(self):
        self.conn.close()

    def test_insert_student(self):
        self.cursor.execute(
            "INSERT INTO students (name, email) VALUES (?, ?)",
            ("Test Student", "test@email.com")
        )
        self.conn.commit()

        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "Test Student")

    def test_unique_email_constraint(self):
        self.cursor.execute(
            "INSERT INTO students (name, email) VALUES (?, ?)",
            ("Student One", "same@email.com")
        )
        self.conn.commit()

        with self.assertRaises(sqlite3.IntegrityError):
            self.cursor.execute(
                "INSERT INTO students (name, email) VALUES (?, ?)",
                ("Student Two", "same@email.com")
            )
            self.conn.commit()

    def test_student_table_exists(self):
        self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='students'"
        )
        table = self.cursor.fetchone()
        self.assertIsNotNone(table)


if __name__ == '__main__':
    unittest.main()