# services.py
from database import get_connection

def add_student(name, email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'INSERT OR IGNORE INTO students (name, email) VALUES (?, ?)',
        (name, email)
    )
    connection.commit()
    connection.close()

def view_students():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    connection.close()
    return rows

def update_student_email(student_name, new_email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'UPDATE students SET email = ? WHERE name = ?',
        (new_email, student_name)
    )
    connection.commit()
    connection.close()

# Courses
def add_course(name, description, pass_mark):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'INSERT OR IGNORE INTO courses (name, description, pass_mark) VALUES (?, ?, ?)',
        (name, description, pass_mark)
    )
    connection.commit()
    connection.close()

def view_courses():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM courses')
    rows = cursor.fetchall()
    connection.close()
    return rows

def update_course_pass_mark(course_name, new_pass_mark):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'UPDATE courses SET pass_mark = ? WHERE name = ?',
        (new_pass_mark, course_name)
    )
    connection.commit()
    connection.close()

# Enrolments
def enrol_student(student_id, course_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'INSERT OR IGNORE INTO enrolments (student_id, course_id) VALUES (?, ?)',
        (student_id, course_id)
    )
    connection.commit()
    connection.close()

def view_enrolments():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM enrolments')
    rows = cursor.fetchall()
    connection.close()
    return rows

# Scores
def record_score(student_id, course_id, score):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'INSERT OR IGNORE INTO scores (student_id, course_id, score) VALUES (?, ?, ?)',
        (student_id, course_id, score)
    )
    connection.commit()
    connection.close()

def update_score(student_id, course_id, new_score):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        'UPDATE scores SET score = ? WHERE student_id = ? AND course_id = ?',
        (new_score, student_id, course_id)
    )
    connection.commit()
    connection.close()