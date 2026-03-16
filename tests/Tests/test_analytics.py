import unittest
import sqlite3
from analytics import run_analytics
import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestAnalytics(unittest.TestCase):

    def setUp(self):
        # Create temporary in-memory database
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()

        # Create tables
        self.cursor.execute('''
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE
        )''')

        self.cursor.execute('''
        CREATE TABLE courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT,
            pass_mark INTEGER
        )''')

        self.cursor.execute('''
        CREATE TABLE scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            course_id INTEGER,
            score INTEGER
        )''')

        # Insert test data
        self.cursor.execute("INSERT INTO students (name,email) VALUES ('Alice','a@mail.com')")
        self.cursor.execute("INSERT INTO students (name,email) VALUES ('Bob','b@mail.com')")

        self.cursor.execute("INSERT INTO courses (name,description,pass_mark) VALUES ('Math','Basic',50)")

        self.cursor.execute("INSERT INTO scores (student_id,course_id,score) VALUES (1,1,80)")
        self.cursor.execute("INSERT INTO scores (student_id,course_id,score) VALUES (2,1,60)")

        self.conn.commit()

    def tearDown(self):
        self.conn.close()

    def test_average_calculation(self):
        df = pd.read_sql("SELECT * FROM scores", self.conn)
        avg = df['score'].mean()
        self.assertEqual(avg, 70)

    def test_pass_classification(self):
        df = pd.read_sql("SELECT * FROM scores", self.conn)
        passed = df[df['score'] >= 50]
        self.assertEqual(len(passed), 2)

    def test_fail_classification(self):
        df = pd.read_sql("SELECT * FROM scores", self.conn)
        failed = df[df['score'] < 50]
        self.assertEqual(len(failed), 0)


if __name__ == '__main__':
    unittest.main()