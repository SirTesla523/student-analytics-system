📁 database.py

Responsible for:

Connecting to SQLite

Enabling foreign keys

Creating tables

Executing parameterized queries

Returning results

Not allowed to:

Contain business rules

Print user messages

Handle CLI logic

📁 models.py

Responsible for:

Student class

Course class

Validation logic

Type hints

Data representation

Not allowed to:

Execute SQL

Open database connections

📁 services.py

Responsible for:

Student CRUD logic

Course CRUD logic

Enrolment logic

Score logic

Calling database layer

This is your “brain”.

📁 analytics.py

Responsible for:

SQL aggregation queries

Average calculations

Ranking logic

Grade distribution

Returning structured results

No printing here.

📁 utils.py

Responsible for:

Grade classification function

ASCII chart builder

Formatting helpers

Possibly CSV helpers

📁 main.py

Responsible for:

CLI parsing (argparse later)

Calling service functions

Calling analytics functions

Printing output