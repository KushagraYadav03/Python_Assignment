
import requests
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "books.db"

API_URL = "https://openlibrary.org/subjects/programming.json?limit=10"


def create_database():
    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL UNIQUE,
            author TEXT,
            publication_year INTEGER
        )
    """)

    connection.commit()

    return connection


def fetch_books():
    print("Fetching books from API...")

    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    books = []

    for book in data.get("works", []):
        title = book.get("title")

        if not title:
            continue

        authors = book.get("authors", [])

        author_names = ", ".join(
            author.get("name", "Unknown")
            for author in authors
        ) or "Unknown"

        year = book.get("first_publish_year")

        books.append((title, author_names, year))

    return books


def save_books(connection, books):
    cursor = connection.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO books (
            title,
            author,
            publication_year
        )
        VALUES (?, ?, ?)
    """, books)

    connection.commit()

    print(f"\n{cursor.rowcount} new books saved successfully.")


def display_books(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
        ORDER BY id
    """)

    records = cursor.fetchall()

    print("\n========== BOOK RECORDS ==========")

    for book in records:
        print(f"\nID: {book[0]}")
        print(f"Title: {book[1]}")
        print(f"Author: {book[2]}")
        print(f"Publication Year: {book[3] or 'Unknown'}")

    print(f"\nTotal books in database: {len(records)}")


def main():
    connection = None

    try:
        connection = create_database()

        books = fetch_books()

        if not books:
            print("No books found in API response.")
            return

        save_books(connection, books)

        display_books(connection)

    except requests.RequestException as error:
        print(f"API Error: {error}")

    except sqlite3.Error as error:
        print(f"Database Error: {error}")

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()
