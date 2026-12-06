
import csv
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "users.db"
CSV_PATH = Path(__file__).parent / "users.csv"


def create_database():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    connection.commit()
    return connection


def read_csv():
    print("Reading user data from CSV file...")

    users = []

    with open(CSV_PATH, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            if name and email:
                users.append((name, email))

    return users


def save_users(connection, users):
    cursor = connection.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
    """, users)

    connection.commit()

    print(f"\n{cursor.rowcount} new users inserted successfully.")


def display_users(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email
        FROM users
        ORDER BY id
    """)

    records = cursor.fetchall()

    print("\n========== USER RECORDS ==========")

    for user in records:
        print(f"\nID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")

    print(f"\nTotal users in database: {len(records)}")


def main():
    connection = None

    try:
        if not CSV_PATH.exists():
            print("CSV file not found.")
            return

        connection = create_database()
        users = read_csv()

        if not users:
            print("No valid users found in CSV.")
            return

        save_users(connection, users)
        display_users(connection)

    except (sqlite3.Error, OSError, KeyError) as error:
        print(f"Error: {error}")

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()
