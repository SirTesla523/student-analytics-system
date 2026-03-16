import sqlite3

def get_connection(db_path='student_system.db'):
    connection = sqlite3.connect(db_path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection