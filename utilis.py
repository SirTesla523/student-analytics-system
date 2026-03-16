def average_score_per_student():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT students.name, AVG(scores.score) as average_score
        FROM scores
        JOIN students ON scores.student_id = students.id
        GROUP BY students.id
    ''')

    rows = cursor.fetchall()
    connection.close()
    return rows

def student_classification():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT students.name,
               AVG(scores.score) as average_score,
               CASE
                   WHEN AVG(scores.score) >= 75 THEN 'Distinction'
                   WHEN AVG(scores.score) >= 60 THEN 'Merit'
                   WHEN AVG(scores.score) >= 50 THEN 'Pass'
                   ELSE 'Fail'
               END as grade
        FROM scores
        JOIN students ON scores.student_id = students.id
        GROUP BY students.id
    ''')
    
    rows = cursor.fetchall()
    connection.close()
    return rows

def pass_rate_per_course():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT courses.name,
               ROUND(
                   SUM(CASE WHEN scores.score >= courses.pass_mark THEN 1 ELSE 0 END) * 100.0
                   / COUNT(scores.id), 2
               ) as pass_rate
        FROM scores
        JOIN courses ON scores.course_id = courses.id
        GROUP BY courses.id
    ''')
    rows = cursor.fetchall()
    connection.close()
    return rows

def student_ranking():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT students.name, AVG(scores.score) as average_score
        FROM scores
        JOIN students ON scores.student_id = students.id
        GROUP BY students.id
        ORDER BY average_score DESC
    ''')

    rows = cursor.fetchall()
    connection.close()
    return rows

