# Name: GALLANONGO, GILBERT B.
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 4, 2026
 
import csv
import math
from pathlib import Path
 
FILE_PATH = Path(__file__).with_name("students.txt")
 
 
def find_student(students, student_id):
    for student in students:
        if student["id"].casefold() == student_id.casefold():
            return student
 
    return None
 
 
def load_students():
    students = []
 
    try:
        with open(FILE_PATH, "r", encoding="utf-8", newline="") as file:
            for row in csv.reader(file):
                if not row:
                    continue
 
                try:
                    student_id, name, section, average_text = row
                    average = float(average_text)
 
                    if not all(value.strip() for value in (student_id, name, section)):
                        raise ValueError
 
                    if not math.isfinite(average) or not 0 <= average <= 100:
                        raise ValueError
 
                    if find_student(students, student_id):
                        raise ValueError
 
                    students.append({
                        "id": student_id,
                        "name": name,
                        "section": section,
                        "average": average,
                    })
                except ValueError:
                    print("Skipped an invalid record:", row)
 
    except FileNotFoundError:
        print("No students.txt yet. Starting with an empty list.")
 
    return students
 
 
def write_records(students, mode):
    # Append for new records; write to replace records after an update.
    with open(FILE_PATH, mode, encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
 
        for student in students:
            writer.writerow([
                student["id"],
                student["name"],
                student["section"],
                student["average"],
            ])
 
 
def read_text(prompt):
    while True:
        value = input(prompt).strip()
 
        if value:
            return value
 
        print("This field cannot be empty.")
 
 
def read_average():
    while True:
        try:
            average = float(input("General average: "))
 
            if not math.isfinite(average) or not 0 <= average <= 100:
                raise ValueError
 
            return average
        except ValueError:
            print("Enter a number from 0 to 100.")
 
 
def display_students(students):
    if not students:
        print("No records found.")
        return
 
    for student in students:
        print(
            f'{student["id"]} | {student["name"]} | '
            f'{student["section"]} | {student["average"]:.2f}'
        )
 
    print(f"Total students: {len(students)}")
 
 
def add_student(students):
    student_id = read_text("Student ID: ")
 
    if find_student(students, student_id):
        print("That student ID already exists.")
        return
 
    student = {
        "id": student_id,
        "name": read_text("Full name: "),
        "section": read_text("Course/section: "),
        "average": read_average(),
    }
 
    # Save before adding to memory so a failed write is not reported as saved.
    write_records([student], "a")
    students.append(student)
    print("Student saved.")
 
 
def search_student(students):
    student_id = read_text("Student ID to search: ")
    student = find_student(students, student_id)
 
    if student:
        display_students([student])
    else:
        print("Student not found.")
 
 
def update_student(students):
    student_id = read_text("Student ID to update: ")
    student = find_student(students, student_id)
 
    if not student:
        print("Student not found.")
        return
 
    updated = {
        "id": student["id"],
        "name": read_text("New full name: "),
        "section": read_text("New course/section: "),
        "average": read_average(),
    }
 
    updated_records = [
        updated if item is student else item
        for item in students
    ]
 
    write_records(updated_records, "w")
    student.update(updated)
    print("Student updated and saved.")
 
 
def main():
    print("GALLANONGO, GILBERT B. | IV-BSIT B")
    students = load_students()
 
    while True:
        print("\n1. Add student")
        print("2. Display all")
        print("3. Search by ID")
        print("4. Update student")
        print("0. Exit")
 
        choice = input("Choose: ").strip()
 
        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except (OSError, UnicodeError, csv.Error) as error:
            print(f"File operation failed: {error}")
 
 
if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Cannot load records: {error}")