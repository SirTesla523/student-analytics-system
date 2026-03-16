import sqlite3
import pandas as pd


def print_bar(label, count):
    bar = '#' * count
    print(f"{label:<12}: {bar}")


def run_analytics(db_path='student_system.db', csv_file='student_report.csv'):
    print("Running analytics...")

    # Connect to database
    conn = sqlite3.connect(db_path)

    # Load data into Pandas DataFrames
    students_df = pd.read_sql('SELECT * FROM students', conn)
    courses_df = pd.read_sql('SELECT * FROM courses', conn)
    scores_df = pd.read_sql('SELECT * FROM scores', conn)

    print("Students rows:", len(students_df))
    print("Courses rows:", len(courses_df))
    print("Scores rows:", len(scores_df))

    # Merge tables
    merged_df = scores_df.merge(
        students_df, left_on='student_id', right_on='id'
    ).merge(
        courses_df, left_on='course_id', right_on='id',
        suffixes=('_student', '_course')
    )

    # Student Average Scores
    student_avg = merged_df.groupby('name_student')['score'].mean().reset_index()
    student_avg['average_score'] = student_avg['score'].round(2)

    # Classification Function
    def classify(score):
        if score >= 75:
            return 'Distinction'
        elif score >= 60:
            return 'Merit'
        elif score >= 50:
            return 'Pass'
        else:
            return 'Fail'

    student_avg['classification'] = student_avg['average_score'].apply(classify)

    # Course Pass Rate
    merged_df['passed'] = merged_df['score'] >= merged_df['pass_mark']
    course_pass = merged_df.groupby('name_course')['passed'].mean().reset_index()
    course_pass['pass_rate'] = (course_pass['passed'] * 100).round(2)

    # Student Ranking
    ranking = student_avg.sort_values(by='average_score', ascending=False).reset_index(drop=True)
    ranking.index += 1

    # Export CSV
    student_avg.to_csv(csv_file, index=False)

    # Display Results
    print("\nStudent Average Scores & Classification")
    print(student_avg[['name_student', 'average_score', 'classification']].to_string(index=False))

    print("\nCourse Pass Rates")
    print(course_pass[['name_course', 'pass_rate']].to_string(index=False))

    print("\nStudent Ranking")
    for idx, row in ranking.iterrows():
        print(f"{idx}. {row['name_student']} | Average Score: {row['average_score']} | Grade: {row['classification']}")

    # ASCII Grade Histogram 
    print("\nGrade Distribution")
    grade_counts = student_avg['classification'].value_counts()

    for grade in ['Distinction', 'Merit', 'Pass', 'Fail']:
        count = grade_counts.get(grade, 0)
        print_bar(grade, count)

    conn.close()
    print(f"\nCSV report saved as: {csv_file}")


# Run directly
if __name__ == "__main__":
    run_analytics()