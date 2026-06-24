"""
Comprehensive Question 2: Smart City Transport System
Demonstrates hierarchical inheritance, multiple inheritance, code reuse.
"""


class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, registration_number, manufacturer, speed):
        self.registration_number = registration_number
        self.manufacturer = manufacturer
        self.speed = speed
        self.is_running = False

    def start(self):
        """Start the vehicle."""
        self.is_running = True
        print(f"{self.manufacturer} vehicle ({self.registration_number}) started.")

    def stop(self):
        """Stop the vehicle."""
        self.is_running = False
        print(f"{self.manufacturer} vehicle ({self.registration_number}) stopped.")

    def display_info(self):
        """Display vehicle information."""
        print(f"Registration: {self.registration_number}")
        print(f"Manufacturer: {self.manufacturer}")
        print(f"Max Speed: {self.speed} km/h")


class Bus(Vehicle):
    """Bus class with route and capacity information."""

    def __init__(self, registration_number, manufacturer, speed, route_number, passenger_capacity):
        super().__init__(registration_number, manufacturer, speed)
        self.route_number = route_number
        self.passenger_capacity = passenger_capacity

    def display_info(self):
        """Display bus information."""
        print("=== Bus Information ===")
        super().display_info()
        print(f"Route Number: {self.route_number}")
        print(f"Passenger Capacity: {self.passenger_capacity}")


class ElectricVehicle:
    """Mixin class for electric vehicle features."""

    def __init__(self, battery_percentage=100, charging_status=False):
        self.battery_percentage = battery_percentage
        self.charging_status = charging_status

    def charge(self, amount):
        """Charge the battery."""
        if not self.charging_status:
            self.charging_status = True
            print(f"Charging started. Current battery: {self.battery_percentage}%")

        self.battery_percentage = min(100, self.battery_percentage + amount)
        print(f"Battery charged to {self.battery_percentage}%")

        if self.battery_percentage >= 100:
            self.charging_status = False
            print("Battery fully charged.")

    def display_battery_status(self):
        """Display battery information."""
        status = "Charging" if self.charging_status else "Not Charging"
        print(f"Battery: {self.battery_percentage}% ({status})")


class ElectricBus(Bus, ElectricVehicle):
    """
    ElectricBus class using multiple inheritance.
    Inherits from both Bus and ElectricVehicle.
    """

    def __init__(self, registration_number, manufacturer, speed, route_number,
                 passenger_capacity, battery_percentage=100):
        # Initialize Bus
        Bus.__init__(self, registration_number, manufacturer, speed,
                     route_number, passenger_capacity)
        # Initialize ElectricVehicle
        ElectricVehicle.__init__(self, battery_percentage)

    def display_info(self):
        """Display electric bus information."""
        print("=== Electric Bus Information ===")
        super().display_info()
        self.display_battery_status()

    def start(self):
        """Override start to check battery."""
        if self.battery_percentage > 0:
            super().start()
        else:
            print("Cannot start - battery is empty. Please charge.")


if __name__ == "__main__":
    # Demonstrate smart city transport system
    print("=== Smart City Transport System ===\n")

    # Create an electric bus
    electric_bus = ElectricBus(
        registration_number="EBUS001",
        manufacturer="Tesla",
        speed=120,
        route_number="Route 42",
        passenger_capacity=80,
        battery_percentage=75
    )

    # Display information
    electric_bus.display_info()
    print()

    # Demonstrate inherited methods
    print("--- Vehicle Operations ---")
    electric_bus.start()
    electric_bus.stop()
    print()

    # Demonstrate electric vehicle features
    print("--- Electric Vehicle Features ---")
    electric_bus.charge(20)
    electric_bus.display_battery_status()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(ElectricBus.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Start the bus again after charging
    print("--- Starting Bus After Charging ---")
    electric_bus.start()