"""
Question 10: Ride-Hailing Application (Advanced)
Demonstrates inheritance, polymorphism, and software design principles.
"""


class Driver:
    """Base class for all drivers."""

    def __init__(self, name, vehicle_registration, rating):
        self.name = name
        self.vehicle_registration = vehicle_registration
        self.rating = rating

    def calculate_earnings(self):
        """Calculate earnings - to be overridden by subclasses."""
        return 0.0

    def display_info(self):
        """Display driver information."""
        print(f"Name: {self.name}")
        print(f"Vehicle Registration: {self.vehicle_registration}")
        print(f"Rating: {self.rating}/5.0")


class TaxiDriver(Driver):
    """Taxi driver earning commission per trip."""

    def __init__(self, name, vehicle_registration, rating, commission_per_trip, trips_completed):
        super().__init__(name, vehicle_registration, rating)
        self.commission_per_trip = commission_per_trip
        self.trips_completed = trips_completed

    def calculate_earnings(self):
        """Calculate earnings based on trips completed."""
        earnings = self.commission_per_trip * self.trips_completed
        print(f"Taxi Driver: {self.name}")
        print(f"Trips Completed: {self.trips_completed}")
        print(f"Commission per Trip: ${self.commission_per_trip:.2f}")
        print(f"Total Earnings: ${earnings:.2f}")
        return earnings

    def display_info(self):
        """Display taxi driver information."""
        print("=== Taxi Driver ===")
        super().display_info()
        print(f"Commission per Trip: ${self.commission_per_trip:.2f}")
        print(f"Trips Completed: {self.trips_completed}")
        print()


class DeliveryDriver(Driver):
    """Delivery driver earning commission based on deliveries."""

    def __init__(self, name, vehicle_registration, rating, commission_per_delivery, deliveries_completed):
        super().__init__(name, vehicle_registration, rating)
        self.commission_per_delivery = commission_per_delivery
        self.deliveries_completed = deliveries_completed

    def calculate_earnings(self):
        """Calculate earnings based on deliveries completed."""
        earnings = self.commission_per_delivery * self.deliveries_completed
        print(f"Delivery Driver: {self.name}")
        print(f"Deliveries Completed: {self.deliveries_completed}")
        print(f"Commission per Delivery: ${self.commission_per_delivery:.2f}")
        print(f"Total Earnings: ${earnings:.2f}")
        return earnings

    def display_info(self):
        """Display delivery driver information."""
        print("=== Delivery Driver ===")
        super().display_info()
        print(f"Commission per Delivery: ${self.commission_per_delivery:.2f}")
        print(f"Deliveries Completed: {self.deliveries_completed}")
        print()


if __name__ == "__main__":
    # Demonstrate ride-hailing application
    print("=== Ride-Hailing Application ===\n")

    drivers = [
        TaxiDriver("Alice Johnson", "TAXI001", 4.8, 15.0, 120),
        DeliveryDriver("Bob Smith", "DEL001", 4.9, 8.5, 200),
        TaxiDriver("Carol White", "TAXI002", 4.7, 14.0, 95),
        DeliveryDriver("David Brown", "DEL002", 4.6, 9.0, 180)
    ]

    total_earnings = 0.0

    for driver in drivers:
        driver.display_info()
        earnings = driver.calculate_earnings()
        total_earnings += earnings
        print(f"Earnings: ${earnings:.2f}\n")

    print(f"Total Driver Earnings: ${total_earnings:.2f}")