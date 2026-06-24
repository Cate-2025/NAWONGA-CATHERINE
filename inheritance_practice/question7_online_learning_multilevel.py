"""
Question 7: Online Learning Platform (Multilevel Inheritance)
Demonstrates multilevel inheritance and inherited behavior across multiple generations.
"""


class User:
    """Base class for all users."""

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def login(self):
        """Login method."""
        print(f"{self.username} logged in successfully.")

    def logout(self):
        """Logout method."""
        print(f"{self.username} logged out successfully.")

    def display_profile(self):
        """Display user profile."""
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")


class Student(User):
    """Student class inheriting from User."""

    def __init__(self, username, email, student_id):
        super().__init__(username, email)
        self.student_id = student_id
        self.enrolled_courses = []

    def enroll_in_course(self, course_name):
        """Enroll in a course."""
        self.enrolled_courses.append(course_name)
        print(f"{self.username} enrolled in {course_name}")

    def view_grades(self):
        """View grades for enrolled courses."""
        print(f"{self.username}'s grades:")
        for course in self.enrolled_courses:
            print(f"  - {course}: Not yet graded")

    def display_profile(self):
        """Override to include student-specific information."""
        print("=== Student Profile ===")
        super().display_profile()
        print(f"Student ID: {self.student_id}")
        print(f"Enrolled Courses: {', '.join(self.enrolled_courses) if self.enrolled_courses else 'None'}")


class TeachingAssistant(Student):
    """Teaching Assistant inheriting from Student."""

    def __init__(self, username, email, student_id, teaching_courses=None):
        super().__init__(username, email, student_id)
        self.teaching_courses = teaching_courses or []

    def assist_in_course(self, course_name):
        """Add teaching responsibility."""
        if course_name not in self.teaching_courses:
            self.teaching_courses.append(course_name)
            print(f"{self.username} is now assisting in {course_name}")

    def grade_assignment(self, course_name, student_name, grade):
        """Grade an assignment."""
        print(f"{self.username} graded {student_name}'s assignment in {course_name}: {grade}")

    def display_profile(self):
        """Override to include TA-specific information."""
        print("=== Teaching Assistant Profile ===")
        super().display_profile()
        print(f"Teaching Courses: {', '.join(self.teaching_courses) if self.teaching_courses else 'None'}")


if __name__ == "__main__":
    # Demonstrate multilevel inheritance
    print("=== Multilevel Inheritance Demo ===\n")

    # Create a teaching assistant
    ta = TeachingAssistant(
        username="john_doe",
        email="john@university.edu",
        student_id="STU001"
    )

    # Access methods from all levels
    ta.login()  # From User
    ta.enroll_in_course("Python Programming")  # From Student
    ta.enroll_in_course("Data Structures")
    ta.assist_in_course("Python Programming")  # From TeachingAssistant
    ta.grade_assignment("Python Programming", "jane_smith", "A")
    ta.view_grades()  # From Student
    print()
    ta.display_profile()  # Overridden method
    ta.logout()  # From User