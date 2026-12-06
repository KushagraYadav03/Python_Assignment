
import csv
import sqlite3
from pathlib import Path


db_path = Path(__file__).parent / "users.db"
csv_path = Path(__file__).parent / "users.csv"


def create_database():
    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()
    return conn


def read_csv():
    print("Reading users from CSV file...")

    users = []

    with open(csv_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            if name and email:
                users.append((name, email))

    return users


def save_users(conn, users):
    cursor = conn.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
    """, users)

    conn.commit()

    print(f"{cursor.rowcount} new users added.")


def display_users(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, email
        FROM users
        ORDER BY id
    """)

    users = cursor.fetchall()

    print("\n========== USER RECORDS ==========")

    for user in users:
        print("\nID:", user[0])
        print("Name:", user[1])
        print("Email:", user[2])

    print(f"\nTotal users: {len(users)}")


def main():
    conn = None

    try:
        if not csv_path.exists():
            print("CSV file not found.")
            return

        conn = create_database()

        users = read_csv()

        if not users:
            print("No valid users found.")
            return

        save_users(conn, users)
        display_users(conn)

    except (sqlite3.Error, OSError, KeyError) as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    main()
