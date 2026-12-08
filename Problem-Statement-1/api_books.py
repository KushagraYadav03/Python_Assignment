
import requests
import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "books.db"
api_url = "https://openlibrary.org/subjects/programming.json?limit=10"


def create_db():
    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL UNIQUE,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()
    return conn


def get_books():
    print("Getting books from API...")

    response = requests.get(api_url, timeout=30)
    response.raise_for_status()

    result = response.json()
    books = []

    for item in result.get("works", []):
        title = item.get("title")

        if title is None:
            continue

        authors = item.get("authors", [])
        author_names = []

        for author in authors:
            author_names.append(author.get("name", "Unknown"))

        author = ", ".join(author_names)
        year = item.get("first_publish_year")

        books.append((title, author or "Unknown", year))

    return books


def save_books(conn, books):
    cursor = conn.cursor()
    count = 0

    for book in books:
        cursor.execute("""
            INSERT OR IGNORE INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, book)

        count += cursor.rowcount

    conn.commit()
    print(f"{count} books added to database.")


def show_books(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books ORDER BY id")
    records = cursor.fetchall()

    print("\nBook Details")

    for record in records:
        print("\nID:", record[0])
        print("Title:", record[1])
        print("Author:", record[2] or "Unknown")
        print("Year:", record[3] or "Unknown")

    print("\nTotal books:", len(records))


def main():
    conn = None

    try:
        conn = create_db()

        books = get_books()

        if not books:
            print("No books available.")
        else:
            save_books(conn, books)
            show_books(conn)

    except requests.RequestException as e:
        print("Error while connecting to API:", e)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    main()
