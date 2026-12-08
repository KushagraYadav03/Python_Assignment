
import os
from pathlib import Path

import requests
import matplotlib.pyplot as plt


url = os.environ.get(
    "STUDENT_SCORES_API_URL",
    "http://127.0.0.1:8000/student_performances"
)


def get_students():
    print("Fetching student data...")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("Invalid API response")

    students = []

    for record in data:
        if not isinstance(record, dict):
            continue

        student = record.get("student", {})

        if not isinstance(student, dict):
            student = {}

        name = student.get("full_name", "Unknown")
        score = float(record["score"])

        students.append({
            "name": name,
            "score": score
        })

    return students


def get_average(students):
    if len(students) == 0:
        raise ValueError("No student data found")

    total = 0

    for student in students:
        total += student["score"]

    average = total / len(students)

    return average


def show_students(students, average):
    print("\nStudent Scores")

    for student in students:
        print("\nName:", student["name"])
        print("Score:", student["score"])

    print("\nAverage Score:", round(average, 2))


def create_chart(students):
    names = []
    scores = []

    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    plt.figure(figsize=(10, 5))
    plt.bar(names, scores)

    plt.xlabel("Student Names")
    plt.ylabel("Scores")
    plt.title("Student Performance")

    plt.xticks(rotation=45)
    plt.ylim(0, 110)
    plt.tight_layout()

    file_path = Path(__file__).parent / "student_scores.png"
    plt.savefig(file_path)

    print("\nChart saved:", file_path)

    plt.show()


def main():
    try:
        students = get_students()

        if len(students) == 0:
            print("No student records found.")
            return

        average = get_average(students)

        show_students(students, average)

        create_chart(students)

    except requests.RequestException as e:
        print("API Error:", e)

    except (KeyError, TypeError, ValueError) as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
