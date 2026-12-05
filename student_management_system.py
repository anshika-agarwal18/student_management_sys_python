import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("students.csv")
FIELDS = ["name", "marks", "roll_number"]


def load_students():
    """Read student records from the CSV file."""
    if not CSV_FILE.exists():
        return []
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_students(students):
    """Write all records to disk so changes persist between runs."""
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()
    roll = input("Roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return
    if any(s["roll_number"] == roll for s in students):
        print("That roll number is already in use.")
        return

    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        marks = float(input("Marks: ").strip())
        if not 0 <= marks <= 100:
            raise ValueError
    except ValueError:
        print("Enter a number from 0 to 100 for marks.")
        return

    students.append({"name": name, "marks": f"{marks:g}", "roll_number": roll})
    save_students(students)
    print("Student added and saved.")


def search_student():
    query = input("Enter roll number or name to search: ").strip().casefold()
    students = load_students()
    matches = [s for s in students if s["roll_number"].casefold() == query
               or query in s["name"].casefold()]
    show_students(matches)


def delete_student():
    roll = input("Roll number to delete: ").strip()
    students = load_students()
    remaining = [s for s in students if s["roll_number"] != roll]
    if len(remaining) == len(students):
        print("No student found with that roll number.")
        return
    save_students(remaining)
    print("Student deleted and changes saved.")


def show_students(students):
    if not students:
        print("No matching students found.")
        return
    print(f"{'Roll number':<15} {'Name':<25} Marks")
    print("-" * 50)
    for student in students:
        print(f"{student['roll_number']:<15} {student['name']:<25} {student['marks']}")


def main():
    actions = {"1": add_student, "2": delete_student,
               "3": search_student, "4": lambda: show_students(load_students())}
    while True:
        print("\nStudent Management System")
        print("1. Add student\n2. Delete student\n3. Search student\n4. List all students\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
