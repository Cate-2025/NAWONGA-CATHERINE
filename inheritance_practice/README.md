# Python Inheritance Practice Solutions

This repository contains comprehensive solutions to Python inheritance practice questions, progressing from basic to advanced concepts.

## 📚 Contents

### Basic Practice Questions (1-10)

1. **question1_university_management.py** - University Management System
   - Concepts: Basic inheritance, super(), code reuse
   - Classes: Person → Student, Lecturer

2. **question2_vehicle_rental.py** - Vehicle Rental Company
   - Concepts: Inheritance, method overriding, polymorphism
   - Classes: Vehicle → Car, Motorcycle

3. **question3_banking_system.py** - Banking System
   - Concepts: Inheritance hierarchies, method specialization
   - Classes: BankAccount → SavingsAccount, CurrentAccount

4. **question4_school_examination.py** - School Examination System
   - Concepts: Method overriding, domain modeling
   - Classes: Learner → Undergraduate, Postgraduate

5. **question5_ecommerce_platform.py** - E-Commerce Platform
   - Concepts: Inheritance and polymorphism
   - Classes: Product → PhysicalProduct, DigitalProduct

6. **question6_employee_payroll.py** - Employee Payroll System
   - Concepts: Method overriding, polymorphism
   - Classes: Employee → FullTimeEmployee, PartTimeEmployee

7. **question7_online_learning_multilevel.py** - Online Learning Platform
   - Concepts: Multilevel inheritance
   - Classes: User → Student → TeachingAssistant

8. **question8_hospital_system.py** - Hospital Information System
   - Concepts: Hierarchical inheritance
   - Classes: Staff → Doctor, Nurse, Pharmacist

9. **question9_smart_home_devices.py** - Smart Home Devices
   - Concepts: Inheritance for shared functionality
   - Classes: SmartDevice → SmartLight, SmartThermostat

10. **question10_ride_hailing.py** - Ride-Hailing Application
    - Concepts: Inheritance, polymorphism, software design
    - Classes: Driver → TaxiDriver, DeliveryDriver

### Challenge Question

11. **challenge_multiple_inheritance.py** - Multiple Inheritance Challenge
    - Concepts: Multiple inheritance, MRO
    - Classes: Student, Employee → StudentEmployee

### Comprehensive Exam-Style Questions

12. **comprehensive_q1_university_ta.py** - University Management with Teaching Assistants
    - Concepts: Single inheritance, multiple inheritance, super(), MRO
    - Classes: Person → Student, Staff → TeachingAssistant(Student, Staff)

13. **comprehensive_q2_smart_city_transport.py** - Smart City Transport System
    - Concepts: Hierarchical inheritance, multiple inheritance, code reuse
    - Classes: Vehicle → Bus, ElectricVehicle (mixin) → ElectricBus(Bus, ElectricVehicle)

14. **comprehensive_q3_hospital_researcher.py** - Hospital with Doctor-Researcher
    - Concepts: Multiple inheritance, MRO, attribute sharing
    - Classes: Employee → Doctor, Researcher → DoctorResearcher(Doctor, Researcher)

15. **comprehensive_q4_ecommerce_tax_discount.py** - E-Commerce with Tax and Discount
    - Concepts: Multiple inheritance, reusable business logic, method composition
    - Classes: Product, Discountable (mixin), Taxable (mixin) → TaxableDiscountableProduct

16. **comprehensive_q5_online_learning_platform.py** - Online Learning Platform
    - Concepts: Single inheritance, multiple inheritance, role modeling
    - Classes: User → Student, Instructor → StudentInstructor(Student, Instructor)

17. **comprehensive_q6_internship_portal.py** - Software Engineering Internship Portal
    - Concepts: Single inheritance, multiple inheritance, method overriding, MRO
    - Classes: User → Student, Supervisor → StudentRepresentative(Student, Supervisor)

## 🎯 Key Concepts Demonstrated

- **Single Inheritance**: One class inherits from one parent
- **Multiple Inheritance**: One class inherits from multiple parents
- **Multilevel Inheritance**: Inheritance chain across multiple generations
- **Hierarchical Inheritance**: Multiple classes inherit from one parent
- **Method Overriding**: Subclasses provide specific implementations
- **Polymorphism**: Same method name, different behaviors
- **super()**: Calling parent class methods
- **MRO (Method Resolution Order)**: Understanding inheritance chain
- **Mixins**: Reusable functionality across unrelated classes

## 🚀 Running the Solutions

Each file is a standalone Python script that can be run independently:

```bash
python question1_university_management.py
python question2_vehicle_rental.py
# ... and so on
```

## 📖 Learning Objectives

These solutions demonstrate:
- Code reuse through inheritance
- Constructor chaining with super()
- Method overriding for specialized behavior
- Multiple inheritance and MRO
- Real-world software design patterns
- Business rule implementation
- Domain modeling

## 🛠️ Technologies

- Python 3.x
- No external dependencies required

## 📝 Author

Created as practice solutions for Python inheritance concepts.

## 📄 License

Educational purposes - feel free to use and modify for learning.