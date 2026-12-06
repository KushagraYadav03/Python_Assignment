
import requests
import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "books.db"
url = "https://openlibrary.org/subjects/programming.json?limit=10"


def create_database():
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


def fetch_books():
    print("Fetching books...")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()
    books = []

    for book in data.get("works", []):
        title = book.get("title")

        if not title:
            continue

        authors = book.get("authors", [])
        author_names = ", ".join(
            author.get("name", "Unknown") for author in authors
        )

        if not author_names:
            author_names = "Unknown"

        year = book.get("first_publish_year")

        books.append((title, author_names, year))

    return books


def save_books(conn, books):
    cursor = conn.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, books)

    conn.commit()

    print(f"{cursor.rowcount} new books added.")


def display_books(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
        ORDER BY id
    """)

    books = cursor.fetchall()

    print("\n========== BOOK RECORDS ==========")

    for book in books:
        print(f"\nID: {book[0]}")
        print(f"Title: {book[1]}")
        print(f"Author: {book[2]}")
        print(f"Publication Year: {book[3] or 'Unknown'}")

    print(f"\nTotal books: {len(books)}")


def main():
    conn = None

    try:
        conn = create_database()

        books = fetch_books()

        if not books:
            print("No books found.")
            return

        save_books(conn, books)
        display_books(conn)

    except requests.RequestException as e:
        print("API Error:", e)

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    main()
