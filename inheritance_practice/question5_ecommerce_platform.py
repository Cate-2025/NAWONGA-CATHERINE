"""
Question 5: E-Commerce Platform
Demonstrates inheritance and polymorphism, extending functionality.
"""


class Product:
    """Base class for all products."""

    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def get_total_cost(self):
        """Get total cost - to be overridden by subclasses."""
        return self.price

    def display_info(self):
        """Display product information."""
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Base Price: ${self.price:.2f}")


class PhysicalProduct(Product):
    """Physical product that requires shipping."""

    def __init__(self, product_id, name, price, shipping_cost):
        super().__init__(product_id, name, price)
        self.shipping_cost = shipping_cost

    def get_total_cost(self):
        """Calculate total cost including shipping."""
        return self.price + self.shipping_cost

    def display_info(self):
        """Display physical product information."""
        print("=== Physical Product ===")
        super().display_info()
        print(f"Shipping Cost: ${self.shipping_cost:.2f}")
        print(f"Total Cost: ${self.get_total_cost():.2f}")
        print()


class DigitalProduct(Product):
    """Digital product that requires download link."""

    def __init__(self, product_id, name, price, download_link):
        super().__init__(product_id, name, price)
        self.download_link = download_link

    def get_total_cost(self):
        """Calculate total cost (no shipping for digital products)."""
        return self.price

    def display_info(self):
        """Display digital product information."""
        print("=== Digital Product ===")
        super().display_info()
        print(f"Download Link: {self.download_link}")
        print(f"Total Cost: ${self.get_total_cost():.2f}")
        print()


if __name__ == "__main__":
    # Demonstrate e-commerce platform
    products = [
        PhysicalProduct("P001", "Laptop", 999.99, 25.00),
        DigitalProduct("D001", "E-Book: Python Programming", 29.99, "https://example.com/download/python"),
        PhysicalProduct("P002", "Smartphone", 699.99, 15.00),
        DigitalProduct("D002", "Online Course: Data Science", 149.99, "https://example.com/course/datascience")
    ]

    print("=== E-Commerce Platform Products ===\n")
    for product in products:
        product.display_info()

    # Calculate total for all products
    total = sum(product.get_total_cost() for product in products)
    print(f"Total value of all products: ${total:.2f}")