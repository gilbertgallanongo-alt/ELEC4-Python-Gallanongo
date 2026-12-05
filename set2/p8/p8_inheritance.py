# Name: GALLANONGO, GILBERT B.
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 4, 2026
 
 
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
 
    def introduce(self):
        return f"I am {self.name}, {self.age} years old."
 
 
class Student(Person):
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section
 
    def introduce(self):
        return (
            f"{super().introduce()} "
            f"I am a {self.course} student from {self.section}."
        )
 
 
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
 
    def introduce(self):
        return (
            f"{super().introduce()} "
            f"I am a teacher handling {self.subject}."
        )
 
 
def main():
    print("GALLANONGO, GILBERT B. | IV-BSIT B")
 
    # These are sample people for the demonstration.
    person = Person("Alex Ramos", 30)
    student = Student("Juan Cruz", 22, "BSIT", "IV-BSIT B")
    teacher = Teacher("Patricia Reyes", 35, "Python Programming")
 
    people = [person, student, teacher]
 
    print("\nPolymorphism demonstration:")
    for member in people:
        print(member.introduce())
 
 
if __name__ == "__main__":
    main()
 
 
# Student and Teacher inherit the common name and age attributes from Person.
# Both child classes use super().__init__() to initialize those attributes.
# Each child overrides introduce() to include information about its own role.
# The loop demonstrates polymorphism because the same introduce() call gives
