from flask import Flask, render_template
import sqlite3
import pandas as pd

app = Flask(__name__)

def get_dashboard_data():
    conn = sqlite3.connect('student_system.db')

    students_df = pd.read_sql("SELECT * FROM students", conn)
    courses_df = pd.read_sql("SELECT * FROM courses", conn)
    scores_df = pd.read_sql("SELECT * FROM scores", conn)

    conn.close()

    if students_df.empty or scores_df.empty:
        return [], [], []

    merged_df = scores_df.merge(
        students_df, left_on='student_id', right_on='id'
    ).merge(
        courses_df, left_on='course_id', right_on='id',
        suffixes=('_student', '_course')
    )

    # Student averages
    student_avg = merged_df.groupby('name_student')['score'].mean().round(2).reset_index()

    # Course pass rate
    merged_df['passed'] = merged_df['score'] >= merged_df['pass_mark']
    course_pass = (
        merged_df.groupby('name_course')['passed']
        .mean()
        .mul(100)
        .round(2)
        .reset_index()
    )

    # Ranking
    ranking = student_avg.sort_values(by='score', ascending=False).reset_index(drop=True)
    ranking.index += 1

    return student_avg.values.tolist(), course_pass.values.tolist(), ranking.values.tolist()


@app.route("/")
def dashboard():
    students, courses, ranking = get_dashboard_data()
    return render_template(
        "dashboard.html",
        students=students,
        courses=courses,
        ranking=ranking
    )

if __name__ == "__main__":
    app.run(debug=True)