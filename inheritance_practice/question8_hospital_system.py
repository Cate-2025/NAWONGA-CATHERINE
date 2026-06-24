"""
Question 8: Hospital Information System (Hierarchical Inheritance)
Demonstrates hierarchical inheritance with shared and specialized behavior.
"""


class Staff:
    """Base class for all hospital staff."""

    def __init__(self, name, staff_id, contact_info):
        self.name = name
        self.staff_id = staff_id
        self.contact_info = contact_info

    def clock_in(self):
        """Common clock-in method for all staff."""
        print(f"{self.name} (ID: {self.staff_id}) clocked in.")

    def display_info(self):
        """Display common staff information."""
        print(f"Name: {self.name}")
        print(f"Staff ID: {self.staff_id}")
        print(f"Contact: {self.contact_info}")


class Doctor(Staff):
    """Doctor class with specialization."""

    def __init__(self, name, staff_id, contact_info, specialization, consultation_fee):
        super().__init__(name, staff_id, contact_info)
        self.specialization = specialization
        self.consultation_fee = consultation_fee

    def diagnose(self, patient_name, condition):
        """Doctor-specific method."""
        print(f"Dr. {self.name} diagnosed {patient_name} with {condition}")

    def display_info(self):
        """Display doctor information."""
        print("=== Doctor Information ===")
        super().display_info()
        print(f"Specialization: {self.specialization}")
        print(f"Consultation Fee: ${self.consultation_fee:.2f}")
        print()


class Nurse(Staff):
    """Nurse class with ward assignment."""

    def __init__(self, name, staff_id, contact_info, ward):
        super().__init__(name, staff_id, contact_info)
        self.ward = ward

    def administer_medication(self, patient_name, medication):
        """Nurse-specific method."""
        print(f"Nurse {self.name} administered {medication} to {patient_name}")

    def display_info(self):
        """Display nurse information."""
        print("=== Nurse Information ===")
        super().display_info()
        print(f"Ward: {self.ward}")
        print()


class Pharmacist(Staff):
    """Pharmacist class with license number."""

    def __init__(self, name, staff_id, contact_info, license_number):
        super().__init__(name, staff_id, contact_info)
        self.license_number = license_number

    def dispense_medication(self, medication, dosage):
        """Pharmacist-specific method."""
        print(f"Pharmacist {self.name} dispensed {medication} ({dosage})")

    def display_info(self):
        """Display pharmacist information."""
        print("=== Pharmacist Information ===")
        super().display_info()
        print(f"License Number: {self.license_number}")
        print()


if __name__ == "__main__":
    # Demonstrate hierarchical inheritance
    print("=== Hospital Staff Management System ===\n")

    # Create different types of staff
    doctor = Doctor(
        name="Sarah Johnson",
        staff_id="DOC001",
        contact_info="sarah@hospital.com",
        specialization="Cardiology",
        consultation_fee=150.0
    )

    nurse = Nurse(
        name="Michael Brown",
        staff_id="NUR001",
        contact_info="michael@hospital.com",
        ward="ICU"
    )

    pharmacist = Pharmacist(
        name="Emily Davis",
        staff_id="PHA001",
        contact_info="emily@hospital.com",
        license_number="LIC123456"
    )

    # Demonstrate common method (clock_in)
    print("--- Clock In ---")
    doctor.clock_in()
    nurse.clock_in()
    pharmacist.clock_in()
    print()

    # Display information for each staff member
    doctor.display_info()
    nurse.display_info()
    pharmacist.display_info()

    # Demonstrate role-specific methods
    print("--- Role-Specific Actions ---")
    doctor.diagnose("John Smith", "Hypertension")
    nurse.administer_medication("John Smith", "Lisinopril 10mg")
    pharmacist.dispense_medication("Aspirin", "100mg")