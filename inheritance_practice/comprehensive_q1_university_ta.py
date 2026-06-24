"""
Comprehensive Question 1: University Management System with Teaching Assistants
Demonstrates single inheritance, multiple inheritance, super(), and MRO.
"""


class Person:
    """Base class for all people at the university."""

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
        """Display student details."""
        print("=== Student Details ===")
        super().display_details()
        print(f"Registration Number: {self.registration_number}")
        print(f"Program: {self.program}")


class Staff(Person):
    """Staff class inheriting from Person."""

    def __init__(self, name, national_id, email, employee_number, department):
        super().__init__(name, national_id, email)
        self.employee_number = employee_number
        self.department = department

    def display_details(self):
        """Display staff details."""
        print("=== Staff Details ===")
        super().display_details()
        print(f"Employee Number: {self.employee_number}")
        print(f"Department: {self.department}")


class TeachingAssistant(Student, Staff):
    """
    Teaching Assistant class inheriting from both Student and Staff.
    Demonstrates multiple inheritance and MRO.
    """

    def __init__(self, name, national_id, email, registration_number, program,
                 employee_number, department, teaching_hours=10):
        # Initialize both parent classes
        Student.__init__(self, name, national_id, email, registration_number, program)
        Staff.__init__(self, name, national_id, email, employee_number, department)
        self.teaching_hours = teaching_hours

    def display_details(self):
        """Display teaching assistant details."""
        print("=== Teaching Assistant Details ===")
        print(f"Name: {self.name}")
        print(f"National ID: {self.national_id}")
        print(f"Email: {self.email}")
        print(f"Registration Number: {self.registration_number}")
        print(f"Program: {self.program}")
        print(f"Employee Number: {self.employee_number}")
        print(f"Department: {self.department}")
        print(f"Teaching Hours: {self.teaching_hours}")

    def teach_course(self, course_name):
        """Teaching assistant specific method."""
        print(f"{self.name} is teaching {course_name}")


if __name__ == "__main__":
    # Demonstrate inheritance hierarchy
    print("=== University Management System ===\n")

    # Create a regular student
    student = Student(
        name="Alice Johnson",
        national_id="ID123456",
        email="alice@university.edu",
        registration_number="REG001",
        program="Computer Science"
    )

    # Create a regular staff member
    staff = Staff(
        name="Dr. Bob Smith",
        national_id="ID789012",
        email="bob@university.edu",
        employee_number="EMP001",
        department="Computer Science"
    )

    # Create a teaching assistant (multiple inheritance)
    ta = TeachingAssistant(
        name="Carol White",
        national_id="ID456789",
        email="carol@university.edu",
        registration_number="REG002",
        program="Computer Science",
        employee_number="EMP002",
        department="Computer Science",
        teaching_hours=15
    )

    # Display details
    student.display_details()
    print()
    staff.display_details()
    print()
    ta.display_details()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(TeachingAssistant.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Demonstrate inherited methods
    print("--- Inherited Methods ---")
    ta.teach_course("Introduction to Programming")
    print(f"TA is also a student in: {ta.program}")
    print(f"TA works in department: {ta.department}")