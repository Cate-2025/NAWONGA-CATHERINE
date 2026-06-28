"""
Student Record Management System
=================================
A menu-driven application to manage student records with CSV and JSON storage,
comprehensive error handling, and logging capabilities.

Author: Student Management System
Date: 2025
"""

import csv
import json
import logging
import os
from datetime import datetime
from typing import Dict, List, Optional

# Configure logging to track all user actions and system errors
logging.basicConfig(
    filename='student_system.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


# Custom Exception for Student Management System
class StudentManagementError(Exception):
    """Custom exception for student management system errors"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class StudentNotFoundError(StudentManagementError):
    """Exception raised when a student is not found"""
    def __init__(self, registration_number: str):
        self.registration_number = registration_number
        message = f"Student with registration number '{registration_number}' not found"
        super().__init__(message)


class DuplicateStudentError(StudentManagementError):
    """Exception raised when trying to add a duplicate student"""
    def __init__(self, registration_number: str):
        self.registration_number = registration_number
        message = f"Student with registration number '{registration_number}' already exists"
        super().__init__(message)


class InvalidInputError(StudentManagementError):
    """Exception raised for invalid user input"""
    def __init__(self, field: str, reason: str):
        self.field = field
        self.reason = reason
        message = f"Invalid input for {field}: {reason}"
        super().__init__(message)


class StudentManager:
    """
    Main class to manage student records.
    Handles CRUD operations with CSV and JSON file storage.
    """
    
    def __init__(self, csv_file: str = 'students.csv', json_file: str = 'students.json'):
        """
        Initialize the StudentManager with file paths.
        
        Args:
            csv_file: Path to CSV file for basic student info
            json_file: Path to JSON file for detailed student info
        """
        self.csv_file = csv_file
        self.json_file = json_file
        self.csv_fields = ['registration_number', 'first_name', 'last_name', 'email']
        self.json_fields = ['address', 'contact', 'program', 'year_of_study']
        
        # Initialize files if they don't exist
        self._initialize_files()
        logger.info("StudentManager initialized successfully")
    
    def _initialize_files(self) -> None:
        """Initialize CSV and JSON files with headers if they don't exist"""
        try:
            # Initialize CSV file
            if not os.path.exists(self.csv_file):
                with open(self.csv_file, 'w', newline='') as csvfile:
                    writer = csv.DictWriter(csvfile, fieldnames=self.csv_fields)
                    writer.writeheader()
                logger.info(f"Created new CSV file: {self.csv_file}")
            
            # Initialize JSON file
            if not os.path.exists(self.json_file):
                with open(self.json_file, 'w') as jsonfile:
                    json.dump({}, jsonfile, indent=4)
                logger.info(f"Created new JSON file: {self.json_file}")
        except Exception as e:
            logger.error(f"Error initializing files: {str(e)}")
            raise StudentManagementError(f"Failed to initialize files: {str(e)}")
    
    def _load_csv_data(self) -> List[Dict]:
        """
        Load student data from CSV file.
        
        Returns:
            List of dictionaries containing student records
        """
        try:
            students = []
            with open(self.csv_file, 'r', newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    students.append(row)
            return students
        except FileNotFoundError:
            logger.error(f"CSV file not found: {self.csv_file}")
            return []
        except Exception as e:
            logger.error(f"Error loading CSV data: {str(e)}")
            raise StudentManagementError(f"Failed to load CSV data: {str(e)}")
    
    def _load_json_data(self) -> Dict:
        """
        Load detailed student data from JSON file.
        
        Returns:
            Dictionary containing detailed student information
        """
        try:
            with open(self.json_file, 'r') as jsonfile:
                return json.load(jsonfile)
        except FileNotFoundError:
            logger.error(f"JSON file not found: {self.json_file}")
            return {}
        except json.JSONDecodeError as e:
            logger.error(f"Error decoding JSON: {str(e)}")
            return {}
        except Exception as e:
            logger.error(f"Error loading JSON data: {str(e)}")
            raise StudentManagementError(f"Failed to load JSON data: {str(e)}")
    
    def _save_json_data(self, data: Dict) -> None:
        """
        Save detailed student data to JSON file.
        
        Args:
            data: Dictionary containing detailed student information
        """
        try:
            with open(self.json_file, 'w') as jsonfile:
                json.dump(data, jsonfile, indent=4)
            logger.info("JSON data saved successfully")
        except Exception as e:
            logger.error(f"Error saving JSON data: {str(e)}")
            raise StudentManagementError(f"Failed to save JSON data: {str(e)}")
    
    def _validate_registration_number(self, reg_number: str) -> None:
        """
        Validate registration number format.
        
        Args:
            reg_number: Registration number to validate
            
        Raises:
            InvalidInputError: If registration number is invalid
        """
        if not reg_number or not reg_number.strip():
            raise InvalidInputError("registration_number", "cannot be empty")
        if len(reg_number) < 3:
            raise InvalidInputError("registration_number", "must be at least 3 characters")
        if not reg_number.replace('/', '').replace('-', '').isalnum():
            raise InvalidInputError("registration_number", "contains invalid characters")
    
    def _validate_email(self, email: str) -> None:
        """
        Validate email format.
        
        Args:
            email: Email to validate
            
        Raises:
            InvalidInputError: If email is invalid
        """
        if not email or not email.strip():
            raise InvalidInputError("email", "cannot be empty")
        if '@' not in email or '.' not in email:
            raise InvalidInputError("email", "must be a valid email address")
    
    def _validate_name(self, name: str, field_name: str) -> None:
        """
        Validate name fields.
        
        Args:
            name: Name to validate
            field_name: Name of the field being validated
            
        Raises:
            InvalidInputError: If name is invalid
        """
        if not name or not name.strip():
            raise InvalidInputError(field_name, "cannot be empty")
        if not name.replace(' ', '').replace('-', '').isalpha():
            raise InvalidInputError(field_name, "must contain only letters, spaces, and hyphens")
    
    def add_student(self, registration_number: str, first_name: str, last_name: str,
                   email: str, address: str = "", contact: str = "",
                   program: str = "", year_of_study: str = "") -> bool:
        """
        Add a new student to the system.
        
        Args:
            registration_number: Unique registration number
            first_name: Student's first name
            last_name: Student's last name
            email: Student's email address
            address: Student's address (optional)
            contact: Student's contact number (optional)
            program: Student's program (optional)
            year_of_study: Student's year of study (optional)
            
        Returns:
            True if student added successfully
            
        Raises:
            DuplicateStudentError: If student already exists
            InvalidInputError: If input validation fails
            StudentManagementError: If file operations fail
        """
        try:
            # Validate inputs
            self._validate_registration_number(registration_number)
            self._validate_name(first_name, "first_name")
            self._validate_name(last_name, "last_name")
            self._validate_email(email)
            
            # Check for duplicate
            students = self._load_csv_data()
            for student in students:
                if student['registration_number'] == registration_number:
                    logger.warning(f"Attempted to add duplicate student: {registration_number}")
                    raise DuplicateStudentError(registration_number)
            
            # Add to CSV
            with open(self.csv_file, 'a', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.csv_fields)
                writer.writerow({
                    'registration_number': registration_number,
                    'first_name': first_name,
                    'last_name': last_name,
                    'email': email
                })
            
            # Add detailed info to JSON
            json_data = self._load_json_data()
            json_data[registration_number] = {
                'address': address,
                'contact': contact,
                'program': program,
                'year_of_study': year_of_study
            }
            self._save_json_data(json_data)
            
            logger.info(f"Student added successfully: {registration_number} - {first_name} {last_name}")
            return True
            
        except (DuplicateStudentError, InvalidInputError):
            raise
        except Exception as e:
            logger.error(f"Error adding student: {str(e)}")
            raise StudentManagementError(f"Failed to add student: {str(e)}")
    
    def view_all_students(self) -> List[Dict]:
        """
        View all students in the system.
        
        Returns:
            List of all student records with details
        """
        try:
            csv_data = self._load_csv_data()
            json_data = self._load_json_data()
            
            # Merge CSV and JSON data
            all_students = []
            for student in csv_data:
                reg_num = student['registration_number']
                student_details = student.copy()
                if reg_num in json_data:
                    student_details.update(json_data[reg_num])
                all_students.append(student_details)
            
            logger.info(f"Viewed all students. Total count: {len(all_students)}")
            return all_students
            
        except Exception as e:
            logger.error(f"Error viewing students: {str(e)}")
            raise StudentManagementError(f"Failed to view students: {str(e)}")
    
    def search_student(self, registration_number: str) -> Dict:
        """
        Search for a student by registration number.
        
        Args:
            registration_number: Registration number to search for
            
        Returns:
            Dictionary containing complete student information
            
        Raises:
            StudentNotFoundError: If student not found
            InvalidInputError: If registration number is invalid
        """
        try:
            self._validate_registration_number(registration_number)
            
            csv_data = self._load_csv_data()
            json_data = self._load_json_data()
            
            # Search in CSV data
            for student in csv_data:
                if student['registration_number'] == registration_number:
                    # Merge with JSON data
                    student_details = student.copy()
                    if registration_number in json_data:
                        student_details.update(json_data[registration_number])
                    logger.info(f"Student found: {registration_number}")
                    return student_details
            
            logger.warning(f"Student not found: {registration_number}")
            raise StudentNotFoundError(registration_number)
            
        except (StudentNotFoundError, InvalidInputError):
            raise
        except Exception as e:
            logger.error(f"Error searching for student: {str(e)}")
            raise StudentManagementError(f"Failed to search for student: {str(e)}")
    
    def update_student(self, registration_number: str, **kwargs) -> bool:
        """
        Update student details.
        
        Args:
            registration_number: Registration number of student to update
            **kwargs: Fields to update (first_name, last_name, email, address, contact, program, year_of_study)
            
        Returns:
            True if update successful
            
        Raises:
            StudentNotFoundError: If student not found
            InvalidInputError: If input validation fails
        """
        try:
            self._validate_registration_number(registration_number)
            
            # Check if student exists
            csv_data = self._load_csv_data()
            student_found = False
            student_index = -1
            
            for i, student in enumerate(csv_data):
                if student['registration_number'] == registration_number:
                    student_found = True
                    student_index = i
                    break
            
            if not student_found:
                logger.warning(f"Attempted to update non-existent student: {registration_number}")
                raise StudentNotFoundError(registration_number)
            
            # Update CSV fields
            csv_fields_to_update = ['first_name', 'last_name', 'email']
            for field in csv_fields_to_update:
                if field in kwargs and kwargs[field]:
                    if field in ['first_name', 'last_name']:
                        self._validate_name(kwargs[field], field)
                    elif field == 'email':
                        self._validate_email(kwargs[field])
                    csv_data[student_index][field] = kwargs[field]
            
            # Save updated CSV data
            with open(self.csv_file, 'w', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.csv_fields)
                writer.writeheader()
                writer.writerows(csv_data)
            
            # Update JSON fields
            json_data = self._load_json_data()
            if registration_number in json_data:
                json_fields_to_update = ['address', 'contact', 'program', 'year_of_study']
                for field in json_fields_to_update:
                    if field in kwargs and kwargs[field]:
                        json_data[registration_number][field] = kwargs[field]
                self._save_json_data(json_data)
            
            logger.info(f"Student updated successfully: {registration_number}")
            return True
            
        except (StudentNotFoundError, InvalidInputError):
            raise
        except Exception as e:
            logger.error(f"Error updating student: {str(e)}")
            raise StudentManagementError(f"Failed to update student: {str(e)}")
    
    def delete_student(self, registration_number: str) -> bool:
        """
        Delete a student from the system.
        
        Args:
            registration_number: Registration number of student to delete
            
        Returns:
            True if deletion successful
            
        Raises:
            StudentNotFoundError: If student not found
            InvalidInputError: If registration number is invalid
        """
        try:
            self._validate_registration_number(registration_number)
            
            # Load data
            csv_data = self._load_csv_data()
            json_data = self._load_json_data()
            
            # Check if student exists
            student_found = False
            for student in csv_data:
                if student['registration_number'] == registration_number:
                    student_found = True
                    break
            
            if not student_found:
                logger.warning(f"Attempted to delete non-existent student: {registration_number}")
                raise StudentNotFoundError(registration_number)
            
            # Remove from CSV
            updated_csv_data = [s for s in csv_data if s['registration_number'] != registration_number]
            with open(self.csv_file, 'w', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.csv_fields)
                writer.writeheader()
                writer.writerows(updated_csv_data)
            
            # Remove from JSON
            if registration_number in json_data:
                del json_data[registration_number]
                self._save_json_data(json_data)
            
            logger.info(f"Student deleted successfully: {registration_number}")
            return True
            
        except (StudentNotFoundError, InvalidInputError):
            raise
        except Exception as e:
            logger.error(f"Error deleting student: {str(e)}")
            raise StudentManagementError(f"Failed to delete student: {str(e)}")


def display_menu() -> None:
    """Display the main menu options"""
    print("\n" + "="*60)
    print("    STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*60)
    print("1. Add a new student")
    print("2. View all students")
    print("3. Search for a student")
    print("4. Update student details")
    print("5. Delete a student record")
    print("6. Exit")
    print("="*60)


def get_user_input(prompt: str, required: bool = True) -> str:
    """
    Get user input with validation.
    
    Args:
        prompt: Prompt message to display
        required: Whether the input is required
        
    Returns:
        User input string
    """
    while True:
        try:
            value = input(prompt).strip()
            if required and not value:
                print("Error: This field is required. Please try again.")
                continue
            return value
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            logger.info("User cancelled operation with Ctrl+C")
            raise
        except Exception as e:
            print(f"Error reading input: {str(e)}")
            logger.error(f"Error reading input: {str(e)}")


def display_student(student: Dict) -> None:
    """
    Display student information in a formatted way.
    
    Args:
        student: Dictionary containing student information
    """
    print("\n" + "-"*60)
    print(f"Registration Number: {student.get('registration_number', 'N/A')}")
    print(f"Name: {student.get('first_name', 'N/A')} {student.get('last_name', 'N/A')}")
    print(f"Email: {student.get('email', 'N/A')}")
    print(f"Address: {student.get('address', 'N/A')}")
    print(f"Contact: {student.get('contact', 'N/A')}")
    print(f"Program: {student.get('program', 'N/A')}")
    print(f"Year of Study: {student.get('year_of_study', 'N/A')}")
    print("-"*60)


def display_all_students(students: List[Dict]) -> None:
    """
    Display all students in a formatted table.
    
    Args:
        students: List of student dictionaries
    """
    if not students:
        print("\nNo students found in the system.")
        return
    
    print("\n" + "="*80)
    print(f"{'Reg. Number':<20} {'Name':<25} {'Email':<30} {'Program':<20}")
    print("="*80)
    
    for student in students:
        reg_num = student.get('registration_number', 'N/A')[:19]
        name = f"{student.get('first_name', '')} {student.get('last_name', '')}"[:24]
        email = student.get('email', 'N/A')[:29]
        program = student.get('program', 'N/A')[:19]
        print(f"{reg_num:<20} {name:<25} {email:<30} {program:<20}")
    
    print("="*80)
    print(f"Total students: {len(students)}")


def add_student_flow(manager: StudentManager) -> None:
    """Handle the add student workflow"""
    print("\n" + "="*60)
    print("ADD NEW STUDENT")
    print("="*60)
    
    try:
        registration_number = get_user_input("Enter registration number: ")
        first_name = get_user_input("Enter first name: ")
        last_name = get_user_input("Enter last name: ")
        email = get_user_input("Enter email address: ")
        address = get_user_input("Enter address (optional): ", required=False)
        contact = get_user_input("Enter contact number (optional): ", required=False)
        program = get_user_input("Enter program (optional): ", required=False)
        year_of_study = get_user_input("Enter year of study (optional): ", required=False)
        
        manager.add_student(
            registration_number=registration_number,
            first_name=first_name,
            last_name=last_name,
            email=email,
            address=address,
            contact=contact,
            program=program,
            year_of_study=year_of_study
        )
        
        print("\n✓ Student added successfully!")
        
    except DuplicateStudentError as e:
        print(f"\n✗ Error: {e.message}")
    except InvalidInputError as e:
        print(f"\n✗ Error: {e.message}")
    except StudentManagementError as e:
        print(f"\n✗ System Error: {e.message}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled.")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        logger.error(f"Unexpected error in add_student_flow: {str(e)}")


def view_all_students_flow(manager: StudentManager) -> None:
    """Handle the view all students workflow"""
    print("\n" + "="*60)
    print("VIEW ALL STUDENTS")
    print("="*60)
    
    try:
        students = manager.view_all_students()
        display_all_students(students)
        
    except StudentManagementError as e:
        print(f"\n✗ System Error: {e.message}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        logger.error(f"Unexpected error in view_all_students_flow: {str(e)}")


def search_student_flow(manager: StudentManager) -> None:
    """Handle the search student workflow"""
    print("\n" + "="*60)
    print("SEARCH FOR STUDENT")
    print("="*60)
    
    try:
        registration_number = get_user_input("Enter registration number to search: ")
        student = manager.search_student(registration_number)
        display_student(student)
        
    except StudentNotFoundError as e:
        print(f"\n✗ {e.message}")
    except InvalidInputError as e:
        print(f"\n✗ Error: {e.message}")
    except StudentManagementError as e:
        print(f"\n✗ System Error: {e.message}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled.")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        logger.error(f"Unexpected error in search_student_flow: {str(e)}")


def update_student_flow(manager: StudentManager) -> None:
    """Handle the update student workflow"""
    print("\n" + "="*60)
    print("UPDATE STUDENT DETAILS")
    print("="*60)
    
    try:
        registration_number = get_user_input("Enter registration number of student to update: ")
        
        # First, show current details
        try:
            current_student = manager.search_student(registration_number)
            print("\nCurrent student details:")
            display_student(current_student)
        except StudentNotFoundError:
            print(f"\n✗ Student with registration number '{registration_number}' not found.")
            return
        
        print("\nEnter new details (press Enter to keep current value):")
        
        # Get updated values
        first_name = get_user_input(f"First name [{current_student.get('first_name', '')}]: ", required=False)
        last_name = get_user_input(f"Last name [{current_student.get('last_name', '')}]: ", required=False)
        email = get_user_input(f"Email [{current_student.get('email', '')}]: ", required=False)
        address = get_user_input(f"Address [{current_student.get('address', '')}]: ", required=False)
        contact = get_user_input(f"Contact [{current_student.get('contact', '')}]: ", required=False)
        program = get_user_input(f"Program [{current_student.get('program', '')}]: ", required=False)
        year_of_study = get_user_input(f"Year of Study [{current_student.get('year_of_study', '')}]: ", required=False)
        
        # Prepare update dictionary (only include non-empty values)
        updates = {}
        if first_name:
            updates['first_name'] = first_name
        if last_name:
            updates['last_name'] = last_name
        if email:
            updates['email'] = email
        if address:
            updates['address'] = address
        if contact:
            updates['contact'] = contact
        if program:
            updates['program'] = program
        if year_of_study:
            updates['year_of_study'] = year_of_study
        
        if not updates:
            print("\nNo changes made.")
            return
        
        manager.update_student(registration_number, **updates)
        print("\n✓ Student details updated successfully!")
        
    except StudentNotFoundError as e:
        print(f"\n✗ {e.message}")
    except InvalidInputError as e:
        print(f"\n✗ Error: {e.message}")
    except StudentManagementError as e:
        print(f"\n✗ System Error: {e.message}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled.")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        logger.error(f"Unexpected error in update_student_flow: {str(e)}")


def delete_student_flow(manager: StudentManager) -> None:
    """Handle the delete student workflow"""
    print("\n" + "="*60)
    print("DELETE STUDENT RECORD")
    print("="*60)
    
    try:
        registration_number = get_user_input("Enter registration number of student to delete: ")
        
        # Confirm deletion
        try:
            student = manager.search_student(registration_number)
            print("\nStudent to be deleted:")
            display_student(student)
            
            confirm = input("\nAre you sure you want to delete this student? (yes/no): ").strip().lower()
            if confirm not in ['yes', 'y']:
                print("\nDeletion cancelled.")
                logger.info(f"Deletion cancelled for student: {registration_number}")
                return
        except StudentNotFoundError:
            print(f"\n✗ Student with registration number '{registration_number}' not found.")
            return
        
        manager.delete_student(registration_number)
        print("\n✓ Student record deleted successfully!")
        
    except StudentNotFoundError as e:
        print(f"\n✗ {e.message}")
    except InvalidInputError as e:
        print(f"\n✗ Error: {e.message}")
    except StudentManagementError as e:
        print(f"\n✗ System Error: {e.message}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled.")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        logger.error(f"Unexpected error in delete_student_flow: {str(e)}")


def main() -> None:
    """
    Main function to run the Student Record Management System.
    Implements the menu-driven interface.
    """
    print("\n" + "="*60)
    print("    WELCOME TO STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*60)
    
    # Initialize the student manager
    try:
        manager = StudentManager()
        logger.info("Application started successfully")
    except Exception as e:
        print(f"\n✗ Failed to initialize the system: {str(e)}")
        logger.critical(f"Application failed to start: {str(e)}")
        return
    
    # Main application loop
    while True:
        try:
            display_menu()
            choice = get_user_input("\nEnter your choice (1-6): ")
            
            if choice == '1':
                add_student_flow(manager)
            elif choice == '2':
                view_all_students_flow(manager)
            elif choice == '3':
                search_student_flow(manager)
            elif choice == '4':
                update_student_flow(manager)
            elif choice == '5':
                delete_student_flow(manager)
            elif choice == '6':
                print("\n" + "="*60)
                print("Thank you for using Student Record Management System!")
                print("="*60)
                logger.info("Application closed by user")
                break
            else:
                print("\n✗ Invalid choice! Please enter a number between 1 and 6.")
                logger.warning(f"Invalid menu choice: {choice}")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\n" + "="*60)
            print("Thank you for using Student Record Management System!")
            print("="*60)
            logger.info("Application closed by user (Ctrl+C)")
            break
        except Exception as e:
            print(f"\n✗ An unexpected error occurred: {str(e)}")
            logger.error(f"Unexpected error in main loop: {str(e)}", exc_info=True)
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()