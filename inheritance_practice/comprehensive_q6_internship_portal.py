"""
Comprehensive Question 6: Software Engineering Internship Portal
Demonstrates single inheritance, multiple inheritance, method overriding, and MRO.
"""


class User:
    """Base class for all users."""

    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def login(self):
        """Login functionality."""
        print(f"{self.name} logged in successfully.")

    def logout(self):
        """Logout functionality."""
        print(f"{self.name} logged out successfully.")

    def display_profile(self):
        """Display user profile."""
        print(f"User ID: {self.user_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


class Student(User):
    """Student class with student-specific attributes."""

    def __init__(self, user_id, name, email, registration_number, course):
        super().__init__(user_id, name, email)
        self.registration_number = registration_number
        self.course = course

    def display_profile(self):
        """Override to include student-specific information."""
        print("=== Student Profile ===")
        super().display_profile()
        print(f"Registration Number: {self.registration_number}")
        print(f"Course: {self.course}")


class Supervisor(User):
    """Company Supervisor class with supervisor-specific attributes."""

    def __init__(self, user_id, name, email, company_name, employee_id):
        super().__init__(user_id, name, email)
        self.company_name = company_name
        self.employee_id = employee_id

    def display_profile(self):
        """Override to include supervisor-specific information."""
        print("=== Supervisor Profile ===")
        super().display_profile()
        print(f"Company: {self.company_name}")
        print(f"Employee ID: {self.employee_id}")

    def evaluate_student(self, student_name, rating, feedback):
        """Supervisor-specific method."""
        print(f"Supervisor {self.name} evaluated {student_name}:")
        print(f"  Rating: {rating}/5")
        print(f"  Feedback: {feedback}")


class StudentRepresentative(Student, Supervisor):
    """
    StudentRepresentative class inheriting from both Student and Supervisor.
    Demonstrates multiple inheritance and MRO.
    """

    def __init__(self, user_id, name, email, registration_number, course,
                 company_name, employee_id, coordination_hours=10):
        # Initialize Student
        Student.__init__(self, user_id, name, email, registration_number, course)
        # Initialize Supervisor
        Supervisor.__init__(self, user_id, name, email, company_name, employee_id)
        self.coordination_hours = coordination_hours
        self.role = "Student Representative"

    def display_profile(self):
        """Override to include combined information."""
        print("=== Student Representative Profile ===")
        print(f"User ID: {self.user_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Registration Number: {self.registration_number}")
        print(f"Course: {self.course}")
        print(f"Company: {self.company_name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Coordination Hours: {self.coordination_hours}")
        print(f"Role: {self.role}")

    def coordinate_placement(self, student_name, company_name):
        """StudentRepresentative-specific method."""
        print(f"Student Representative {self.name} coordinated placement for {student_name} at {company_name}")

    def display_mro(self):
        """Display Method Resolution Order."""
        print("Method Resolution Order (MRO):")
        for i, cls in enumerate(StudentRepresentative.mro(), 1):
            print(f"  {i}. {cls.__name__}")


if __name__ == "__main__":
    # Demonstrate internship portal
    print("=== Software Engineering Internship Portal ===\n")

    # Create a regular student
    student = Student(
        user_id="USR001",
        name="Alice Johnson",
        email="alice@university.edu",
        registration_number="REG001",
        course="Software Engineering"
    )

    # Create a regular supervisor
    supervisor = Supervisor(
        user_id="USR002",
        name="Bob Smith",
        email="bob@techcorp.com",
        company_name="TechCorp Inc.",
        employee_id="EMP001"
    )

    # Create a student representative (multiple inheritance)
    student_rep = StudentRepresentative(
        user_id="USR003",
        name="Carol White",
        email="carol@university.edu",
        registration_number="REG002",
        course="Software Engineering",
        company_name="TechCorp Inc.",
        employee_id="EMP002",
        coordination_hours=15
    )

    # Demonstrate student functionality
    print("--- Student Operations ---")
    student.login()
    student.display_profile()
    student.logout()
    print()

    # Demonstrate supervisor functionality
    print("--- Supervisor Operations ---")
    supervisor.login()
    supervisor.display_profile()
    supervisor.evaluate_student("Alice Johnson", 4.5, "Excellent performance")
    supervisor.logout()
    print()

    # Demonstrate student representative functionality
    print("--- Student Representative Operations ---")
    student_rep.login()
    student_rep.display_profile()
    student_rep.coordinate_placement("David Brown", "TechCorp Inc.")
    student_rep.evaluate_student("Alice Johnson", 4.5, "Great teamwork")
    student_rep.logout()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order ---")
    student_rep.display_mro()
    print()

    # Demonstrate inherited attributes and methods
    print("--- Inherited Attributes and Methods ---")
    print(f"Name (from User): {student_rep.name}")
    print(f"Email (from User): {student_rep.email}")
    print(f"Registration Number (from Student): {student_rep.registration_number}")
    print(f"Course (from Student): {student_rep.course}")
    print(f"Company (from Supervisor): {student_rep.company_name}")
    print(f"Employee ID (from Supervisor): {student_rep.employee_id}")
    print()

    # Demonstrate method overriding
    print("--- Method Overriding ---")
    print("Student's display_profile():")
    student.display_profile()
    print("\nSupervisor's display_profile():")
    supervisor.display_profile()
    print("\nStudentRepresentative's display_profile():")
    student_rep.display_profile()