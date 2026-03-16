import sqlite3
import pandas as pd
from logger import log_action
import argparse

def run_analytics(db_path='student_system.db', csv_file='student_report.csv'):
    # Connect to the database
    conn = sqlite3.connect(db_path)

    # Load tables into Pandas DataFrames
    students_df = pd.read_sql('SELECT * FROM students', conn)
    courses_df = pd.read_sql('SELECT * FROM courses', conn)
    scores_df = pd.read_sql('SELECT * FROM scores', conn)

    # Merge scores with students and courses
    merged_df = scores_df.merge(students_df, left_on='student_id', right_on='id') \
                         .merge(courses_df, left_on='course_id', right_on='id', suffixes=('_student', '_course'))

    # Calculate student average scores
    student_avg = merged_df.groupby('name_student')['score'].mean().reset_index()
    student_avg['average_score'] = student_avg['score'].round(2)

    # Add performance classification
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

    # Calculate course pass rate
    merged_df['passed'] = merged_df['score'] >= merged_df['pass_mark']
    course_pass = merged_df.groupby('name_course')['passed'].mean().reset_index()
    course_pass['pass_rate'] = (course_pass['passed'] * 100).round(2)

    # Ranking students
    ranking = student_avg.sort_values(by='average_score', ascending=False).reset_index(drop=True)
    ranking.index += 1  # start ranking at 1

    # Export to CSV
    # Combine student averages and classification into one DataFrame
    csv_df = student_avg[['name_student', 'average_score', 'classification']].copy()
    csv_df.to_csv(csv_file, index=False)

    # Print outputs to terminal
    print("\nStudent Average Scores & Classification:")
    print(csv_df.to_string(index=False))

    print("\nCourse Pass Rates:")
    print(course_pass[['name_course', 'pass_rate']].to_string(index=False))

    print("\nStudent Ranking:")
    for idx, row in ranking.iterrows():
        print(f"{idx}. {row['name_student']} | Average Score: {row['average_score']} | Grade: {row['classification']}")

    # Close the connection
    conn.close()


if __name__ == "__main__":
    run_analytics()

#for CLI Controller
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Student Analytics System")

    parser.add_argument("command", help="Command to run")

    args = parser.parse_args()

    if args.command == "add_data":
        print("Adding sample data...")
        # call your data insertion functions here

    elif args.command == "analytics":
        print("Running analytics...")
        run_analytics()

    elif args.command == "report":
        print("Generating CSV report...")
        # call CSV export function here

    else:
        print("Unknown command")

    