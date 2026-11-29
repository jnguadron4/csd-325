# Name: Jonathan Guadron
# Date: November 29, 2026
# Assignment: Module 8.2
# Purpose: Load, display, update, and save a student list using JSON.

import json
from pathlib import Path


def print_students(students):
    """Display each student's name, ID, and email."""
    for student in students:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']}, "
            f"Email = {student['Email']}"
        )


def main():
    """Read the student list, add a student, and save the changes."""
    file_path = Path(__file__).parent / "Student.json"

    # Load the existing student records.
    with open(file_path, "r", encoding="utf-8") as file:
        students = json.load(file)

    print("Original Student List")
    print_students(students)

    # Add my information using a fictional ID and email.
    students.append({
        "F_Name": "Jonathan",
        "L_Name": "Guadron",
        "Student_ID": 12345,
        "Email": "jonathan.guadron@example.com"
    })

    print("\nUpdated Student List")
    print_students(students)

    # Write the complete updated list to keep the JSON file valid.
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

    print("\nStudent.json was updated.")


if __name__ == "__main__":
    main()