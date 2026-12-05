# Name: GALLANONGO, GILBERT B.
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026
 
import math
 
 
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)
 
    def get_grade(self):
        return self.__grade
 
    def set_grade(self, grade):
        if (
            isinstance(grade, bool)
            or not isinstance(grade, (int, float))
            or not math.isfinite(grade)
            or not 0 <= grade <= 100
        ):
            raise ValueError("Grade must be a number from 0 to 100.")
 
        self.__grade = grade
 
    def update_information(self, name, grade):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name cannot be empty.")
 
        # Validate first before changing the student's information.
        self.set_grade(grade)
        self.name = name.strip()
 
    def display_information(self):
        print(
            f"{self.student_id} | {self.name} | "
            f"Grade: {self.get_grade():.2f}"
        )
 
 
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title
 
    def display_information(self):
        print(f"Subject: {self.code} - {self.title}")
 
 
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []
 
    def add_student(self, student):
        for existing in self.students:
            if existing.student_id == student.student_id:
                raise ValueError("Student is already in this section.")
 
        self.students.append(student)
 
    def display_information(self):
        print(f"\nSection: {self.name}")
        self.subject.display_information()
 
        for student in self.students:
            student.display_information()
 
        print(f"Total students: {len(self.students)}")
 
 
def main():
    print("GALLANONGO, GILBERT B. | IV-BSIT B")
 
    students = [
        Student("2026-001", "Gilbert Gallanongo", 90),
        Student("2026-002", "Juan Cruz", 85),
        Student("2026-003", "Maria Santos", 92),
    ]
 
    print("\nBefore update:")
    for student in students:
        student.display_information()
 
    students[1].update_information("Juan Dela Cruz", 89)
 
    print("\nAfter update:")
    for student in students:
        student.display_information()
 
    print("\nInvalid grade test:")
    try:
        students[0].set_grade(150)
    except ValueError as error:
        print("Rejected:", error)
 
    print("Grade after rejected update:", students[0].get_grade())
 
    # A Section holds Student objects and refers to a Subject object.
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT B", subject)
 
    for student in students:
        section.add_student(student)
 
    section.display_information()
 
 
if __name__ == "__main__":
    main()