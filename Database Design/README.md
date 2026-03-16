Students Table

id (Primary Key)

name (Required)

email (Unique, Required)

created_at (Required)


Courses Table

id (Primary Key)

name (Required)


description

pass_mark (Required)


Enrolments Table

id (Primary Key)

student_id (Foreign Key → students)

course_id (Foreign Key → courses)

Unique combination of student_id and course_id


Scores Table

id (Primary Key)

student_id (Foreign Key → students)

course_id (Foreign Key → courses)

score (Must be between 0 and 100)

Unique combination of student_id and course_id