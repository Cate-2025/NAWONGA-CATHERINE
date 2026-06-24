"""
Question 1: University Management System
Demonstrates basic inheritance, constructor inheritance using super(), and code reuse.
"""


class Person:
    """Base class representing a person at the university."""

    def __init__(self, name, national_id, email):
        self.name = name
        self.national_id = national_id
        self.email = email

    def display_details(self):
        """Display common person details."""
        print(f"Name: {self.name}")
        print(f"National ID: {self.national_id}")
        print(f"Email: {self.email}")


class Student(Person):
    """Student class inheriting from Person."""

    def __init__(self, name, national_id, email, registration_number, program):
        super().__init__(name, national_id, email)
        self.registration_number = registration_number
        self.program = program

    def display_details(self):
        """Display student details including inherited attributes."""
        print("=== Student Details ===")
        super().display_details()
        print(f"Registration Number: {self.registration_number}")
        print(f"Program: {self.program}")
        print()


class Lecturer(Person):
    """Lecturer class inheriting from Person."""

    def __init__(self, name, national_id, email, department):
        super().__init__(name, national_id, email)
        self.department = department

    def display_details(self):
        """Display lecturer details including inherited attributes."""
        print("=== Lecturer Details ===")
        super().display_details()
        print(f"Department: {self.department}")
        print()


if __name__ == "__main__":
    # Demonstrate inheritance
    student = Student(
        name="Alice Johnson",
        national_id="ID123456",
        email="alice@university.edu",
        registration_number="REG001",
        program="Computer Science"
    )

    lecturer = Lecturer(
        name="Dr. Bob Smith",
        national_id="ID789012",
        email="bob@university.edu",
        department="Computer Science"
    )

    student.display_details()
    lecturer.display_details()