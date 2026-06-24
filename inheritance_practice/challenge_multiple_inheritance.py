"""
Challenge Question: Multiple Inheritance
Demonstrates multiple inheritance and Method Resolution Order (MRO).
"""


class Student:
    """Student class with student-specific attributes and methods."""

    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
        self.gpa = 0.0

    def calculate_gpa(self, grades):
        """Calculate GPA from grades."""
        if grades:
            self.gpa = sum(grades) / len(grades)
            print(f"GPA calculated: {self.gpa:.2f}")
        return self.gpa

    def display_student_info(self):
        """Display student information."""
        print(f"Student: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")
        print(f"GPA: {self.gpa:.2f}")

    def study(self, subject):
        """Student-specific method."""
        print(f"{self.name} is studying {subject}")


class Employee:
    """Employee class with employee-specific attributes and methods."""

    def __init__(self, name, employee_id, department, salary):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary

    def calculate_bonus(self, percentage):
        """Calculate bonus based on percentage of salary."""
        bonus = self.salary * (percentage / 100)
        print(f"Bonus calculated: ${bonus:.2f} ({percentage}% of ${self.salary:.2f})")
        return bonus

    def display_employee_info(self):
        """Display employee information."""
        print(f"Employee: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Department: {self.department}")
        print(f"Salary: ${self.salary:.2f}")

    def work(self, task):
        """Employee-specific method."""
        print(f"{self.name} is working on {task}")


class StudentEmployee(Student, Employee):
    """
    StudentEmployee class inheriting from both Student and Employee.
    Demonstrates multiple inheritance and MRO.
    """

    def __init__(self, name, student_id, course, employee_id, department, salary, hours_per_week=20):
        # Initialize both parent classes
        Student.__init__(self, name, student_id, course)
        Employee.__init__(self, name, employee_id, department, salary)
        self.hours_per_week = hours_per_week
        self.role = "Student Employee"

    def calculate_earnings(self):
        """Calculate weekly earnings based on hours worked."""
        # Assuming hourly rate is salary / (40 hours * 4 weeks)
        hourly_rate = self.salary / 160
        weekly_earnings = hourly_rate * self.hours_per_week
        print(f"Weekly Earnings: ${weekly_earnings:.2f} ({self.hours_per_week} hours @ ${hourly_rate:.2f}/hr)")
        return weekly_earnings

    def display_info(self):
        """Display combined student and employee information."""
        print("=== Student Employee Information ===")
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Course: {self.course}")
        print(f"Department: {self.department}")
        print(f"Salary: ${self.salary:.2f}")
        print(f"GPA: {self.gpa:.2f}")
        print(f"Hours/Week: {self.hours_per_week}")
        print()

    def balance_work_study(self):
        """StudentEmployee-specific method."""
        print(f"{self.name} is balancing work ({self.hours_per_week} hrs/week) and studies")


if __name__ == "__main__":
    # Demonstrate multiple inheritance
    print("=== Multiple Inheritance Demo ===\n")

    # Create a student employee
    student_emp = StudentEmployee(
        name="John Doe",
        student_id="STU001",
        course="Computer Science",
        employee_id="EMP001",
        department="IT",
        salary=2000.0,
        hours_per_week=15
    )

    # Display MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(StudentEmployee.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Access attributes and methods from both parent classes
    print("--- Accessing Student Attributes/Methods ---")
    student_emp.display_student_info()
    student_emp.study("Data Structures")
    student_emp.calculate_gpa([3.8, 3.9, 4.0, 3.7])
    print()

    print("--- Accessing Employee Attributes/Methods ---")
    student_emp.display_employee_info()
    student_emp.work("Software Development")
    student_emp.calculate_bonus(10)
    print()

    # Access StudentEmployee-specific methods
    print("--- StudentEmployee-Specific Methods ---")
    student_emp.display_info()
    student_emp.balance_work_study()
    student_emp.calculate_earnings()
    print()

    # Demonstrate that both parent methods are accessible
    print("--- Demonstrating Both Parent Methods ---")
    student_emp.study("Algorithms")  # From Student
    student_emp.work("Project Deployment")  # From Employee