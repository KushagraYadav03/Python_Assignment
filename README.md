# Python Assignment

This project demonstrates three practical Python concepts:

- Fetching data from a REST API and saving it to a SQLite database
- Analyzing API data and creating a bar chart with Matplotlib
- Importing CSV data into a SQLite database

## Project Structure

```text
Python_Assignment/
|-- database/
|   |-- books_api.py
|   `-- books.db
|-- student_scores/
|   |-- student_scores.py
|   `-- student_scores.png
|-- csv_import/
|   |-- csv_import.py
|   |-- users.csv
|   `-- users.db
`-- README.md
```

## Requirements

- Python 3
- Internet connection
- Required Python packages:
  - `requests`
  - `matplotlib`

## Installation

Open a terminal in the project folder and install the packages:

```powershell
python -m pip install requests matplotlib
```

To use a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests matplotlib
```

## Run the Projects

### 1. Book API and Database

This script fetches programming books from the Open Library API and saves them to a SQLite database.

```powershell
python database\books_api.py
```

The data is saved in [database/books.db](/C:/Users/kusha/Desktop/Python_Assignment/database/books.db).

### 2. Student Scores Visualization

This script fetches student scores from an API, calculates the average score, and generates a bar chart.

```powershell
cd student_scores
python student_scores.py
```

The chart is saved as [student_scores/student_scores.png](/C:/Users/kusha/Desktop/Python_Assignment/student_scores/student_scores.png).

### 3. CSV Import

This script reads `users.csv` and imports valid records into a SQLite database.

```powershell
python csv_import\csv_import.py
```

The data is saved in [csv_import/users.db](/C:/Users/kusha/Desktop/Python_Assignment/csv_import/users.db).

## Database Tables

### Books

The `database/books.db` database contains the `books` table:

- `id`
- `title`
- `author`
- `publication_year`

### Users

The `csv_import/users.db` database contains the `users` table:

- `id`
- `name`
- `email`
