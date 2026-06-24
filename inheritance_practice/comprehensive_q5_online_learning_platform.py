"""
Comprehensive Question 5: Online Learning Platform
Demonstrates single inheritance, multiple inheritance, and software role modeling.
"""


class User:
    """Base class for all users."""

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def login(self):
        """Login functionality."""
        print(f"{self.username} logged in successfully.")

    def logout(self):
        """Logout functionality."""
        print(f"{self.username} logged out successfully.")

    def display_profile(self):
        """Display user profile."""
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")


class Student(User):
    """Student class with student-specific functionality."""

    def __init__(self, username, email, student_id):
        super().__init__(username, email)
        self.student_id = student_id
        self.enrolled_courses = []
        self.grades = {}

    def enroll_in_course(self, course_name):
        """Enroll in a course."""
        if course_name not in self.enrolled_courses:
            self.enrolled_courses.append(course_name)
            print(f"{self.username} enrolled in {course_name}")
        else:
            print(f"{self.username} is already enrolled in {course_name}")

    def view_grades(self):
        """View grades for enrolled courses."""
        print(f"{self.username}'s Grades:")
        if self.grades:
            for course, grade in self.grades.items():
                print(f"  {course}: {grade}")
        else:
            print("  No grades available yet")

    def display_profile(self):
        """Override to include student-specific information."""
        print("=== Student Profile ===")
        super().display_profile()
        print(f"Student ID: {self.student_id}")
        print(f"Enrolled Courses: {', '.join(self.enrolled_courses) if self.enrolled_courses else 'None'}")


class Instructor(User):
    """Instructor class with instructor-specific functionality."""

    def __init__(self, username, email, instructor_id, expertise):
        super().__init__(username, email)
        self.instructor_id = instructor_id
        self.expertise = expertise
        self.courses_teaching = []

    def create_course(self, course_name):
        """Create a new course."""
        if course_name not in self.courses_teaching:
            self.courses_teaching.append(course_name)
            print(f"Instructor {self.username} created course: {course_name}")
        else:
            print(f"Course {course_name} already exists")

    def grade_assignment(self, student_name, course_name, grade):
        """Grade an assignment."""
        print(f"Instructor {self.username} graded {student_name}'s assignment in {course_name}: {grade}")

    def display_profile(self):
        """Override to include instructor-specific information."""
        print("=== Instructor Profile ===")
        super().display_profile()
        print(f"Instructor ID: {self.instructor_id}")
        print(f"Expertise: {self.expertise}")
        print(f"Courses Teaching: {', '.join(self.courses_teaching) if self.courses_teaching else 'None'}")


class StudentInstructor(Student, Instructor):
    """
    StudentInstructor class inheriting from both Student and Instructor.
    Demonstrates multiple inheritance.
    """

    def __init__(self, username, email, student_id, instructor_id, expertise):
        # Initialize Student
        Student.__init__(self, username, email, student_id)
        # Initialize Instructor
        Instructor.__init__(self, username, email, instructor_id, expertise)
        self.role = "Student Instructor"

    def display_profile(self):
        """Override to include combined information."""
        print("=== Student Instructor Profile ===")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Student ID: {self.student_id}")
        print(f"Instructor ID: {self.instructor_id}")
        print(f"Expertise: {self.expertise}")
        print(f"Enrolled Courses: {', '.join(self.enrolled_courses) if self.enrolled_courses else 'None'}")
        print(f"Courses Teaching: {', '.join(self.courses_teaching) if self.courses_teaching else 'None'}")
        print(f"Role: {self.role}")

    def teach_and_learn(self, course_name):
        """StudentInstructor-specific method."""
        if course_name in self.courses_teaching and course_name in self.enrolled_courses:
            print(f"{self.username} is both teaching and learning {course_name}")
        else:
            print(f"{self.username} is not involved with {course_name} in both roles")


if __name__ == "__main__":
    # Demonstrate online learning platform
    print("=== Online Learning Platform ===\n")

    # Create a regular student
    student = Student(
        username="alice_student",
        email="alice@university.edu",
        student_id="STU001"
    )

    # Create a regular instructor
    instructor = Instructor(
        username="bob_instructor",
        email="bob@university.edu",
        instructor_id="INS001",
        expertise="Computer Science"
    )

    # Create a student instructor (multiple inheritance)
    student_instructor = StudentInstructor(
        username="charlie_si",
        email="charlie@university.edu",
        student_id="STU002",
        instructor_id="INS002",
        expertise="Data Science"
    )

    # Demonstrate student functionality
    print("--- Student Operations ---")
    student.login()
    student.enroll_in_course("Python Programming")
    student.enroll_in_course("Data Structures")
    student.display_profile()
    student.logout()
    print()

    # Demonstrate instructor functionality
    print("--- Instructor Operations ---")
    instructor.login()
    instructor.create_course("Machine Learning")
    instructor.create_course("Python Programming")
    instructor.grade_assignment("alice_student", "Python Programming", "A")
    instructor.display_profile()
    instructor.logout()
    print()

    # Demonstrate student instructor functionality
    print("--- Student Instructor Operations ---")
    student_instructor.login()
    student_instructor.enroll_in_course("Machine Learning")
    student_instructor.create_course("Data Science")
    student_instructor.teach_and_learn("Machine Learning")
    student_instructor.display_profile()
    student_instructor.logout()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(StudentInstructor.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Demonstrate inherited behavior from both parents
    print("--- Inherited Behavior ---")
    student_instructor.login()  # From User
    student_instructor.enroll_in_course("Algorithms")  # From Student
    student_instructor.create_course("Statistics")  # From Instructor
    student_instructor.view_grades()  # From Student
    student_instructor.grade_assignment("alice_student", "Python Programming", "B+")  # From Instructor