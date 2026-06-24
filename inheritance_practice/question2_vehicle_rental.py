"""
Question 2: Vehicle Rental Company
Demonstrates inheritance, method overriding, and polymorphism.
"""


class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, registration_number, rental_price_per_day):
        self.registration_number = registration_number
        self.rental_price_per_day = rental_price_per_day

    def calculate_rental_cost(self, days):
        """Calculate total rental cost."""
        return self.rental_price_per_day * days

    def display_info(self):
        """Display vehicle information."""
        print(f"Registration: {self.registration_number}")
        print(f"Daily Rate: ${self.rental_price_per_day}")


class Car(Vehicle):
    """Car class inheriting from Vehicle."""

    def __init__(self, registration_number, rental_price_per_day, seating_capacity):
        super().__init__(registration_number, rental_price_per_day)
        self.seating_capacity = seating_capacity

    def display_info(self):
        """Override to display car-specific information."""
        print("=== Car Information ===")
        super().display_info()
        print(f"Seating Capacity: {self.seating_capacity}")
        print()


class Motorcycle(Vehicle):
    """Motorcycle class inheriting from Vehicle."""

    def __init__(self, registration_number, rental_price_per_day, engine_capacity):
        super().__init__(registration_number, rental_price_per_day)
        self.engine_capacity = engine_capacity

    def display_info(self):
        """Override to display motorcycle-specific information."""
        print("=== Motorcycle Information ===")
        super().display_info()
        print(f"Engine Capacity: {self.engine_capacity}cc")
        print()


if __name__ == "__main__":
    # Demonstrate polymorphism
    vehicles = [
        Car("CAR001", 50, 5),
        Motorcycle("MOTO001", 30, 650),
        Car("CAR002", 75, 7)
    ]

    for vehicle in vehicles:
        vehicle.display_info()
        cost = vehicle.calculate_rental_cost(5)
        print(f"5-day rental cost: ${cost}\n")