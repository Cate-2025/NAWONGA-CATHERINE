"""
Comprehensive Question 3: Hospital Information System with DoctorResearcher
Demonstrates multiple inheritance, MRO, and attribute sharing.
"""


class Employee:
    """Base class for all hospital employees."""

    def __init__(self, employee_id, name, contact_info):
        self.employee_id = employee_id
        self.name = name
        self.contact_info = contact_info

    def display_employee_details(self):
        """Display employee details."""
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Contact: {self.contact_info}")


class Doctor(Employee):
    """Doctor class with specialization and consultation fee."""

    def __init__(self, employee_id, name, contact_info, specialization, consultation_fee):
        super().__init__(employee_id, name, contact_info)
        self.specialization = specialization
        self.consultation_fee = consultation_fee

    def display_doctor_details(self):
        """Display doctor-specific details."""
        print("=== Doctor Details ===")
        self.display_employee_details()
        print(f"Specialization: {self.specialization}")
        print(f"Consultation Fee: ${self.consultation_fee:.2f}")

    def diagnose(self, patient_name, condition):
        """Doctor-specific method."""
        print(f"Dr. {self.name} diagnosed {patient_name} with {condition}")


class Researcher(Employee):
    """Researcher class with research area and publications."""

    def __init__(self, employee_id, name, contact_info, research_area, publications):
        super().__init__(employee_id, name, contact_info)
        self.research_area = research_area
        self.publications = publications

    def display_researcher_details(self):
        """Display researcher-specific details."""
        print("=== Researcher Details ===")
        self.display_employee_details()
        print(f"Research Area: {self.research_area}")
        print(f"Number of Publications: {self.publications}")

    def publish_paper(self, title):
        """Researcher-specific method."""
        print(f"{self.name} published paper: '{title}'")
        self.publications += 1
        print(f"Total publications: {self.publications}")


class DoctorResearcher(Doctor, Researcher):
    """
    DoctorResearcher class inheriting from both Doctor and Researcher.
    Demonstrates multiple inheritance and MRO.
    """

    def __init__(self, employee_id, name, contact_info, specialization,
                 consultation_fee, research_area, publications=0):
        # Initialize Doctor
        Doctor.__init__(self, employee_id, name, contact_info,
                       specialization, consultation_fee)
        # Initialize Researcher
        Researcher.__init__(self, employee_id, name, contact_info,
                           research_area, publications)

    def display_details(self):
        """Display combined doctor and researcher details."""
        print("=== Doctor-Researcher Details ===")
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Contact: {self.contact_info}")
        print(f"Specialization: {self.specialization}")
        print(f"Consultation Fee: ${self.consultation_fee:.2f}")
        print(f"Research Area: {self.research_area}")
        print(f"Publications: {self.publications}")

    def conduct_research(self, topic):
        """DoctorResearcher-specific method."""
        print(f"Dr. {self.name} is conducting research on: {topic}")


if __name__ == "__main__":
    # Demonstrate hospital system with doctor-researcher
    print("=== Hospital Information System ===\n")

    # Create a regular doctor
    doctor = Doctor(
        employee_id="DOC001",
        name="Dr. Sarah Johnson",
        contact_info="sarah@hospital.com",
        specialization="Cardiology",
        consultation_fee=150.0
    )

    # Create a regular researcher
    researcher = Researcher(
        employee_id="RES001",
        name="Dr. Michael Brown",
        contact_info="michael@hospital.com",
        research_area="Cancer Research",
        publications=25
    )

    # Create a doctor-researcher (multiple inheritance)
    doctor_researcher = DoctorResearcher(
        employee_id="DR001",
        name="Dr. Emily Davis",
        contact_info="emily@hospital.com",
        specialization="Neurology",
        consultation_fee=200.0,
        research_area="Brain Disorders",
        publications=18
    )

    # Display details
    print("--- Doctor ---")
    doctor.display_doctor_details()
    print()

    print("--- Researcher ---")
    researcher.display_researcher_details()
    print()

    print("--- Doctor-Researcher ---")
    doctor_researcher.display_details()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(DoctorResearcher.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Demonstrate inherited methods from both parents
    print("--- Inherited Methods ---")
    doctor_researcher.diagnose("John Smith", "Migraine")  # From Doctor
    doctor_researcher.publish_paper("Advances in Neurology")  # From Researcher
    print()

    # DoctorResearcher-specific method
    print("--- DoctorResearcher-Specific ---")
    doctor_researcher.conduct_research("Alzheimer's Disease")