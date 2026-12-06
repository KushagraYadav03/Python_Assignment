
import requests
import matplotlib.pyplot as plt


url = (
    "https://databasesample.com/mock/"
    "curriculum-mapping-and-alignment-tool/"
    "student_performances"
)


def fetch_student_data():
    print("Fetching student data...")

    response = requests.get(
        url,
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
        raise ValueError("Invalid API response")

    students = []

    for record in records:
        student_info = record.get("student", {})

        if not isinstance(student_info, dict):
            student_info = {}

        name = student_info.get(
            "full_name",
            f"Student {record['student_id']}"
        )

        score = float(record["score"])

        students.append({
            "name": name,
            "score": score
        })

    return students


def calculate_average(students):
    total = sum(student["score"] for student in students)

    average = total / len(students)

    return average


def display_students(students, average):
    print("\n========== STUDENT SCORES ==========")

    for student in students:
        print("Student:", student["name"])
        print("Score:", student["score"])
        print("-" * 30)

    print(f"\nAverage Score: {average:.2f}")


def create_bar_chart(students):
    names = []
    scores = []

    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    plt.figure(figsize=(12, 6))

    plt.bar(names, scores)

    plt.xlabel("Student Names")
    plt.ylabel("Scores")
    plt.title("Student Performance")

    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, 110)

    plt.tight_layout()
    plt.savefig("student_scores.png")

    print("\nChart saved successfully.")

    plt.show()


def main():
    try:
        students = fetch_student_data()

        if not students:
            print("No student records found.")
            return

        average = calculate_average(students)

        display_students(students, average)

        create_bar_chart(students)

    except requests.RequestException as e:
        print("API Error:", e)

    except (KeyError, TypeError, ValueError) as e:
        print("Data Error:", e)


if __name__ == "__main__":
    main()
