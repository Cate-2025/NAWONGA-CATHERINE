"""
Question 9: Smart Home Devices
Demonstrates inheritance for shared functionality and extensibility.
"""


class SmartDevice:
    """Base class for all smart devices."""

    def __init__(self, device_id, name, location):
        self.device_id = device_id
        self.name = name
        self.location = location
        self.is_on = False

    def turn_on(self):
        """Turn on the device."""
        self.is_on = True
        print(f"{self.name} turned ON in {self.location}")

    def turn_off(self):
        """Turn off the device."""
        self.is_on = False
        print(f"{self.name} turned OFF in {self.location}")

    def display_status(self):
        """Display device status."""
        status = "ON" if self.is_on else "OFF"
        print(f"{self.name} ({self.device_id}) - Status: {status}")


class SmartLight(SmartDevice):
    """Smart light with brightness control."""

    def __init__(self, device_id, name, location, brightness=100):
        super().__init__(device_id, name, location)
        self.brightness = brightness  # 0-100

    def set_brightness(self, level):
        """Set brightness level."""
        if 0 <= level <= 100:
            self.brightness = level
            print(f"{self.name} brightness set to {self.brightness}%")
        else:
            print("Brightness must be between 0 and 100")

    def display_status(self):
        """Override to include brightness information."""
        super().display_status()
        if self.is_on:
            print(f"Brightness: {self.brightness}%")


class SmartThermostat(SmartDevice):
    """Smart thermostat with temperature control."""

    def __init__(self, device_id, name, location, current_temp=20.0, target_temp=22.0):
        super().__init__(device_id, name, location)
        self.current_temp = current_temp
        self.target_temp = target_temp

    def set_temperature(self, temperature):
        """Set target temperature."""
        self.target_temp = temperature
        print(f"{self.name} target temperature set to {self.target_temp}°C")

    def adjust_temperature(self):
        """Simulate temperature adjustment."""
        if self.is_on:
            print(f"Adjusting temperature from {self.current_temp}°C to {self.target_temp}°C")
            self.current_temp = self.target_temp
        else:
            print("Device is off. Turn it on first.")

    def display_status(self):
        """Override to include temperature information."""
        super().display_status()
        if self.is_on:
            print(f"Current: {self.current_temp}°C | Target: {self.target_temp}°C")


if __name__ == "__main__":
    # Demonstrate smart home devices
    print("=== Smart Home System ===\n")

    # Create devices
    living_room_light = SmartLight("SL001", "Living Room Light", "Living Room", 80)
    bedroom_thermostat = SmartThermostat("ST001", "Bedroom Thermostat", "Bedroom", 21.0, 23.0)

    # Demonstrate inherited power management
    print("--- Power Management ---")
    living_room_light.turn_on()
    living_room_light.set_brightness(50)
    living_room_light.display_status()
    print()

    bedroom_thermostat.turn_on()
    bedroom_thermostat.set_temperature(24.0)
    bedroom_thermostat.adjust_temperature()
    bedroom_thermostat.display_status()
    print()

    # Turn off devices
    living_room_light.turn_off()
    bedroom_thermostat.turn_off()