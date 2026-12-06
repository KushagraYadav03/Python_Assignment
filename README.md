# Python Assignment

Ye project Python ke teen practical concepts cover karta hai:

- REST API se data lena aur SQLite database mein save karna
- API data ka analysis aur Matplotlib bar chart banana
- CSV file se data import karke SQLite database mein save karna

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

Project folder mein terminal open karein aur packages install karein:

```powershell
python -m pip install requests matplotlib
```

Virtual environment use karna ho to:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests matplotlib
```

## Run the Projects

### 1. Book API aur Database

Open Library API se programming books fetch karta hai aur SQLite database mein save karta hai.

```powershell
python database\books_api.py
```

Data [database/books.db](/C:/Users/kusha/Desktop/Python_Assignment/database/books.db) mein save hota hai.

### 2. Student Scores Visualization

API se student scores fetch karta hai, average calculate karta hai aur bar chart generate karta hai.

```powershell
cd student_scores
python student_scores.py
```

Chart [student_scores/student_scores.png](/C:/Users/kusha/Desktop/Python_Assignment/student_scores/student_scores.png) mein save hota hai.

### 3. CSV Import

`users.csv` file read karke valid records SQLite database mein import karta hai.

```powershell
python csv_import\csv_import.py
```

Data [csv_import/users.db](/C:/Users/kusha/Desktop/Python_Assignment/csv_import/users.db) mein save hota hai.

## Database Tables

### Books

`database/books.db` mein `books` table:

- `id`
- `title`
- `author`
- `publication_year`

### Users

`csv_import/users.db` mein `users` table:

- `id`
- `name`
- `email`
