"""
Question 6: Employee Payroll System
Demonstrates method overriding, polymorphism, and payroll modeling.
"""


class Employee:
    """Base class for all employees."""

    def __init__(self, name, employee_number):
        self.name = name
        self.employee_number = employee_number

    def calculate_pay(self):
        """Calculate pay - to be overridden by subclasses."""
        return 0.0

    def display_info(self):
        """Display employee information."""
        print(f"Name: {self.name}")
        print(f"Employee Number: {self.employee_number}")


class FullTimeEmployee(Employee):
    """Full-time employee with monthly salary."""

    def __init__(self, name, employee_number, monthly_salary):
        super().__init__(name, employee_number)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        """Calculate monthly pay for full-time employee."""
        print(f"Full-time Employee: {self.name}")
        print(f"Monthly Salary: ${self.monthly_salary:.2f}")
        return self.monthly_salary

    def display_info(self):
        """Display full-time employee information."""
        print("=== Full-Time Employee ===")
        super().display_info()
        print(f"Monthly Salary: ${self.monthly_salary:.2f}")
        print()


class PartTimeEmployee(Employee):
    """Part-time employee paid hourly."""

    def __init__(self, name, employee_number, hourly_rate, hours_worked):
        super().__init__(name, employee_number)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        """Calculate pay based on hours worked."""
        pay = self.hourly_rate * self.hours_worked
        print(f"Part-time Employee: {self.name}")
        print(f"Hours Worked: {self.hours_worked}")
        print(f"Hourly Rate: ${self.hourly_rate:.2f}")
        print(f"Total Pay: ${pay:.2f}")
        return pay

    def display_info(self):
        """Display part-time employee information."""
        print("=== Part-Time Employee ===")
        super().display_info()
        print(f"Hourly Rate: ${self.hourly_rate:.2f}")
        print(f"Hours Worked: {self.hours_worked}")
        print()


if __name__ == "__main__":
    # Demonstrate payroll system
    employees = [
        FullTimeEmployee("Alice Johnson", "EMP001", 5000.0),
        PartTimeEmployee("Bob Smith", "EMP002", 25.0, 80),
        FullTimeEmployee("Carol White", "EMP003", 6500.0),
        PartTimeEmployee("David Brown", "EMP004", 30.0, 120)
    ]

    print("=== Employee Payroll System ===\n")
    total_payroll = 0.0

    for employee in employees:
        employee.display_info()
        pay = employee.calculate_pay()
        total_payroll += pay
        print(f"Pay: ${pay:.2f}\n")

    print(f"Total Payroll: ${total_payroll:.2f}")