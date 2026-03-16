# class for the student, course and enrolment tables in the database
class Student:
    def __init__(self, student_id: int, name: str, email: str):
        self.id = student_id
        self.name = name
        self.email = email

# The Course and Enrolment classes are added to represent the courses and enrolments tables in the database.
class Course:
    def __init__(self, course_id: int, name: str, description: str, pass_mark: int):
        self.id = course_id
        self.name = name
        self.description = description
        self.pass_mark = pass_mark
        
# The Enrolment class represents the enrolments table in the database, which links students to courses.
class Enrolment:
    def __init__(self, enrolment_id: int, student_id: int, course_id: int):
        self.id = enrolment_id
        self.student_id = student_id
        self.course_id = course_id

