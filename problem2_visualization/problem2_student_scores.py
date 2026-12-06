
import requests
import matplotlib.pyplot as plt

API_URL = (
    "https://databasesample.com/mock/"
    "curriculum-mapping-and-alignment-tool/"
    "student_performances"
)


def fetch_student_data():
    print("Fetching student scores from API...")

    response = requests.get(
        API_URL,
        params={
            "_page": 1,
            "_limit": 10,
            "_expand": "student"
        },
        timeout=30
    )

    response.raise_for_status()

    records = response.json()

    if not isinstance(records, list):
        raise ValueError("Invalid API response.")

    students = []

    for record in records:
        student_details = record.get("student", {})

        if not isinstance(student_details, dict):
            student_details = {}

        student = {
            "name": student_details.get(
                "full_name",
                f"Student {record['student_id']}"
            ),
            "score": float(record["score"])
        }

        students.append(student)

    return students


def calculate_average(students):
    total_score = sum(student["score"] for student in students)

    return total_score / len(students)


def display_students(students, average):
    print("\n========== STUDENT TEST SCORES ==========")

    for student in students:
        print(f"Student: {student['name']}")
        print(f"Score: {student['score']}")
        print("-" * 35)

    print(f"\nAverage Score: {average:.2f}")


def create_bar_chart(students):
    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    plt.figure(figsize=(12, 6))

    plt.bar(names, scores)

    plt.xlabel("Student Names")
    plt.ylabel("Test Scores")
    plt.title("Student Test Scores Visualization")

    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, 110)

    plt.tight_layout()
    plt.savefig("student_scores.png")

    print("\nBar chart saved successfully!")

    plt.show()


def main():
    try:
        students = fetch_student_data()

        if not students:
            print("No student data found.")
            return

        average = calculate_average(students)

        display_students(students, average)

        create_bar_chart(students)

    except requests.RequestException as error:
        print(f"API Error: {error}")

    except (KeyError, TypeError, ValueError) as error:
        print(f"Data Processing Error: {error}")


if __name__ == "__main__":
    main()
