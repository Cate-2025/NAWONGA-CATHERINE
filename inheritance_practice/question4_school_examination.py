"""
Question 4: School Examination System
Demonstrates method overriding, domain modeling, and inheritance design.
"""


class Learner:
    """Base class for all learners."""

    def __init__(self, name, registration_number):
        self.name = name
        self.registration_number = registration_number

    def display_info(self):
        """Display learner information."""
        print(f"Name: {self.name}")
        print(f"Registration Number: {self.registration_number}")

    def calculate_final_grade(self):
        """Calculate final grade - to be overridden by subclasses."""
        pass


class Undergraduate(Learner):
    """Undergraduate student graded out of 100."""

    def __init__(self, name, registration_number, score):
        super().__init__(name, registration_number)
        self.score = score  # Score out of 100

    def calculate_final_grade(self):
        """Calculate grade based on score out of 100."""
        if self.score >= 90:
            grade = 'A'
        elif self.score >= 80:
            grade = 'B'
        elif self.score >= 70:
            grade = 'C'
        elif self.score >= 60:
            grade = 'D'
        else:
            grade = 'F'

        print(f"Undergraduate Grade: {grade} (Score: {self.score}/100)")
        return grade

    def display_info(self):
        """Display undergraduate information."""
        print("=== Undergraduate Student ===")
        super().display_info()
        print(f"Score: {self.score}/100")
        print(f"Final Grade: {self.calculate_final_grade()}")
        print()


class Postgraduate(Learner):
    """Postgraduate student graded using coursework and research scores."""

    def __init__(self, name, registration_number, coursework_score, research_score):
        super().__init__(name, registration_number)
        self.coursework_score = coursework_score  # Out of 50
        self.research_score = research_score  # Out of 50

    def calculate_final_grade(self):
        """Calculate grade based on coursework (50%) and research (50%)."""
        total = self.coursework_score + self.research_score
        percentage = (total / 100) * 100

        if percentage >= 90:
            grade = 'A'
        elif percentage >= 80:
            grade = 'B'
        elif percentage >= 70:
            grade = 'C'
        elif percentage >= 60:
            grade = 'D'
        else:
            grade = 'F'

        print(f"Postgraduate Grade: {grade}")
        print(f"  Coursework: {self.coursework_score}/50")
        print(f"  Research: {self.research_score}/50")
        print(f"  Total: {total}/100 ({percentage}%)")
        return grade

    def display_info(self):
        """Display postgraduate information."""
        print("=== Postgraduate Student ===")
        super().display_info()
        print(f"Coursework Score: {self.coursework_score}/50")
        print(f"Research Score: {self.research_score}/50")
        print(f"Final Grade: {self.calculate_final_grade()}")
        print()


if __name__ == "__main__":
    # Demonstrate examination system
    undergrad = Undergraduate("John Doe", "UG001", 85)
    postgrad = Postgraduate("Jane Smith", "PG001", 42, 45)

    undergrad.display_info()
    postgrad.display_info()