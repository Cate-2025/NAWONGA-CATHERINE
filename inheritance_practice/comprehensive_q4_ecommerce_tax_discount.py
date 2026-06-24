"""
Comprehensive Question 4: E-Commerce Platform with Tax and Discount
Demonstrates multiple inheritance, reusable business logic, and method composition.
"""


class Product:
    """Base class for all products."""

    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def display_info(self):
        """Display product information."""
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Price: ${self.price:.2f}")


class Discountable:
    """Mixin class for discountable items."""

    def __init__(self, discount_percentage=0.0):
        self.discount_percentage = discount_percentage

    def apply_discount(self):
        """Calculate discounted price."""
        discount_amount = self.price * (self.discount_percentage / 100)
        discounted_price = self.price - discount_amount
        print(f"Discount: {self.discount_percentage}% (${discount_amount:.2f})")
        print(f"Price after discount: ${discounted_price:.2f}")
        return discounted_price

    def set_discount(self, percentage):
        """Set discount percentage."""
        if 0 <= percentage <= 100:
            self.discount_percentage = percentage
            print(f"Discount set to {percentage}%")
        else:
            print("Discount must be between 0 and 100")


class Taxable:
    """Mixin class for taxable items."""

    def __init__(self, tax_rate=0.0):
        self.tax_rate = tax_rate

    def calculate_tax(self, price):
        """Calculate tax amount."""
        tax_amount = price * (self.tax_rate / 100)
        print(f"Tax: {self.tax_rate}% (${tax_amount:.2f})")
        return tax_amount

    def set_tax_rate(self, rate):
        """Set tax rate."""
        if 0 <= rate <= 100:
            self.tax_rate = rate
            print(f"Tax rate set to {rate}%")
        else:
            print("Tax rate must be between 0 and 100")


class TaxableDiscountableProduct(Product, Discountable, Taxable):
    """
    Product that is both taxable and discountable.
    Demonstrates multiple inheritance with mixins.
    """

    def __init__(self, product_id, name, price, discount_percentage=0.0, tax_rate=0.0):
        # Initialize Product
        Product.__init__(self, product_id, name, price)
        # Initialize Discountable
        Discountable.__init__(self, discount_percentage)
        # Initialize Taxable
        Taxable.__init__(self, tax_rate)

    def calculate_final_price(self):
        """Calculate final selling price with discount and tax."""
        print("=== Calculating Final Price ===")

        # Apply discount first
        discounted_price = self.apply_discount()

        # Then apply tax on discounted price
        tax_amount = self.calculate_tax(discounted_price)

        # Final price
        final_price = discounted_price + tax_amount
        print(f"Final Selling Price: ${final_price:.2f}")
        return final_price

    def display_info(self):
        """Display complete product information."""
        print("=== Product Information ===")
        super().display_info()
        print(f"Discount: {self.discount_percentage}%")
        print(f"Tax Rate: {self.tax_rate}%")
        print()


if __name__ == "__main__":
    # Demonstrate e-commerce platform
    print("=== E-Commerce Platform ===\n")

    # Create products with different combinations
    regular_product = TaxableDiscountableProduct(
        product_id="P001",
        name="Laptop",
        price=999.99,
        discount_percentage=10.0,
        tax_rate=8.5
    )

    digital_product = TaxableDiscountableProduct(
        product_id="P002",
        name="Software License",
        price=299.99,
        discount_percentage=15.0,
        tax_rate=8.5
    )

    # Display and calculate prices
    regular_product.display_info()
    regular_product.calculate_final_price()
    print()

    digital_product.display_info()
    digital_product.calculate_final_price()
    print()

    # Demonstrate MRO
    print("--- Method Resolution Order (MRO) ---")
    for i, cls in enumerate(TaxableDiscountableProduct.mro(), 1):
        print(f"{i}. {cls.__name__}")
    print()

    # Demonstrate individual mixin methods
    print("--- Individual Mixin Methods ---")
    regular_product.set_discount(20.0)
    regular_product.set_tax_rate(10.0)
    regular_product.calculate_final_price()