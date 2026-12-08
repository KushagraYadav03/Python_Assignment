# Python Assignment

This repository contains Python scripts for solving three exercises under Problem Statement 1:

1. Get programming book information from the Open Library API, save it in a SQLite database and display the records.
2. Fetch student scores from a REST API, calculate the average score and create a bar chart to show student performance.
3. Read user information from a CSV file and save it into a SQLite database.

## Project Directory

```text
Python_Assignment/
|
|-- Problem-Statement-1/
|   |-- api_books.py
|   |-- student_scores.py
|   |-- student_scores_api.py
|   |-- csv_to_sqlite.py
|   |-- test_student_scores.py
|   `-- users.csv
|
|-- Problem-Statement-2/
|   `-- answers.md
|
|-- Problem-Statement-3/
|   `-- project.md
|
|-- requirements.txt
`-- README.md
```

Problem Statements 2 and 3 also include my thoughts and understanding of the overall project.

## Requirements

You need Python 3 installed on your system. Internet access is required to fetch book data from Open Library. The student score example also uses a small local REST API to provide sample student records.

First, create and activate a virtual environment and install the required packages.

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

## Running the scripts

All commands should be executed from the root directory of the repository.

### 1. Books API and SQLite

```powershell
python Problem-Statement-1\api_books.py
```

This script gets programming book data from the Open Library subjects API and saves it in a SQLite database.

The database file will be created at:

```text
Problem-Statement-1\books.db
```

The script also avoids saving duplicate records for the same book title and prints the retrieved information on the screen.

### 2. Student scores

First, open a separate PowerShell window and start the local REST API. Keep it running while executing the next script.

```powershell
python Problem-Statement-1\student_scores_api.py
```

Now, open another PowerShell window, go to the repository root and run:

```powershell
$env:STUDENT_SCORES_API_URL = "http://127.0.0.1:8000/student_performances"

python Problem-Statement-1\student_scores.py
```

This will fetch the student records, calculate the average score and generate a bar chart showing student performance.

The chart will be saved as:

```text
Problem-Statement-1\student_scores.png
```

If you want to use another REST API, you can change the URL using the same environment variable.

The API is expected to return a JSON list containing student scores. It can also include `student_id` and `student.full_name` fields.

### 3. CSV to SQLite

```powershell
python Problem-Statement-1\csv_to_sqlite.py
```

This script reads user information from `users.csv` and stores it in a SQLite database.

The CSV file should contain `name` and `email` columns. Records with an email address that already exists are skipped to avoid duplicates.

### 4. Running tests

To run the student score unit tests, use:

```powershell
python -m unittest discover -s Problem-Statement-1 -p "test_*.py"
```

This runs the available test files and displays the test results in the terminal.

## Generated files

The database files, generated chart, Python cache files and virtual environment are created while running the scripts. These generated files and the virtual environment are not included in version control.