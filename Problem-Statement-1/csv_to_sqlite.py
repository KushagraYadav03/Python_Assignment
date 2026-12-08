
import csv
import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "users.db"
csv_path = Path(__file__).parent / "users.csv"


def create_db():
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


def read_users():
    print("Reading users from CSV...")
    users = []

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row.get("name", "").strip()
            email = row.get("email", "").strip()

            if name and email:
                users.append((name, email))

    return users


def save_users(conn, users):
    cursor = conn.cursor()
    count = 0

    for user in users:
        cursor.execute("""
            INSERT OR IGNORE INTO users (name, email)
            VALUES (?, ?)
        """, user)

        count += cursor.rowcount

    conn.commit()
    print(f"{count} new users added.")


def show_users(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users ORDER BY id")
    records = cursor.fetchall()

    print("\nUser Records")

    for user in records:
        print("\nID:", user[0])
        print("Name:", user[1])
        print("Email:", user[2])

    print("\nTotal users:", len(records))


def main():
    conn = None

    try:
        if not csv_path.exists():
            print("CSV file not found.")
            return

        conn = create_db()

        users = read_users()

        if len(users) == 0:
            print("No valid users found.")
        else:
            save_users(conn, users)
            show_users(conn)

    except (sqlite3.Error, OSError, KeyError) as e:
        print("Something went wrong:", e)

    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
