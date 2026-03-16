# Student Analytics System

## Project Description

The Student Analytics System is a Python-based data management and analytics application designed to manage student performance records and generate insightful academic reports.

The system allows users to:

• Store student and course information in a structured database
• Record student scores
• Perform analytics on student performance
• Export reports as CSV files
• Visualize grade distributions in the terminal
• View analytics on a web dashboard
• Use a command-line interface for operations
• Maintain logs of major system actions
• Import student data from CSV files

This project demonstrates database design, data analytics, backend development, testing, and software organization best practices.

---

## How to Install

### Clone or Download the Project

Download the project folder and open it in VS Code or your terminal.

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

---

## How to Run

### Run Main Application

```bash
python main.py
```

### Run Analytics Only

```bash
python analytics.py
```

### Run Web Dashboard

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

### Run CLI Commands

```bash
python cli.py --help
```

### Run Tests

```bash
python -m pytest Tests/
```

---

## 🗄️ Database Design Explanation

The system uses SQLite for persistent storage.

### Tables

#### **Students**

Stores student personal information.

| Field | Type    | Description          |
| ----- | ------- | -------------------- |
| id    | INTEGER | Primary key          |
| name  | TEXT    | Student full name    |
| email | TEXT    | Unique email address |

#### **Courses**

Stores course details.

| Field       | Type    | Description                    |
| ----------- | ------- | ------------------------------ |
| id          | INTEGER | Primary key                    |
| name        | TEXT    | Course name                    |
| description | TEXT    | Course description             |
| pass_mark   | INTEGER | Minimum score required to pass |

#### **Enrolments**

Links students to courses (many-to-many relationship).

| Field      | Type    | Description             |
| ---------- | ------- | ----------------------- |
| id         | INTEGER | Primary key             |
| student_id | INTEGER | References Students(id) |
| course_id  | INTEGER | References Courses(id)  |

#### **Scores**

Stores student performance per course.

| Field      | Type    | Description             |
| ---------- | ------- | ----------------------- |
| id         | INTEGER | Primary key             |
| student_id | INTEGER | References Students(id) |
| course_id  | INTEGER | References Courses(id)  |
| score      | INTEGER | Score (0–100)           |

### Relationships

• One student can enroll in many courses
• One course can have many students
• Each student receives one score per course

Foreign keys enforce referential integrity and cascading deletes ensure related records are removed automatically.

---

## Analytics Explanation

The analytics module uses **Pandas** for data processing.

### Analytics Performed

#### Student Average Scores

Calculates mean score across courses for each student.

#### Student Classification

Students are categorized based on performance:

| Average Score | Classification |
| ------------- | -------------- |
| ≥ 75          | Distinction    |
| 60–74         | Merit          |
| 50–59         | Pass           |
| < 50          | Fail           |

#### Course Pass Rate

Calculates percentage of students passing each course.

#### Student Ranking

Ranks students from highest to lowest average score.

#### ASCII Grade Histogram

Displays grade distribution using terminal bar charts.

Example:

```
Grade Distribution
Distinction : ####
Merit       : ###
Pass        : ##
Fail        : #
```

#### CSV Report Export

Analytics results are exported to:

```
student_report.csv
```

#### Web Dashboard

Analytics are displayed visually using a Flask-based web interface.

---

## Example Output

### Terminal Output

```
Student Average Scores & Classification
Name               Average   Grade
Relebohile Mokone   85.00     Distinction
Kabelo Kane         70.00     Merit

Course Pass Rates
Python Basics       100%
Data Structures     100%

Student Ranking
1. Relebohile Mokone — 85.00
2. Kabelo Kane — 70.00
```

### CSV Output

| Student           | Average Score | Classification |
| ----------------- | ------------- | -------------- |
| Relebohile Mokone | 85.00         | Distinction    |
| Kabelo Kane       | 70.00         | Merit          |

### Web Dashboard

The dashboard displays:

• Student performance table
• Course pass rates
• Ranking list
• Clean visual layout for analytics

---

## Testing

The project uses **pytest** for automated testing.

Tests cover:

• Database operations
• Analytics calculations
• Error handling scenarios

Run tests with:

```bash
python -m pytest Tests/
```

---

## Project Extensions Implemented

✔ Logging system
✔ CLI command controller
✔ ASCII data visualizations
✔ CSV data import
✔ Web analytics dashboard
✔ Automated testing with pytest

---

## Author

Relebohile Morake
Student Analytics System Project

---

## License

This project is for educational purposes.
# student-analytics-system
