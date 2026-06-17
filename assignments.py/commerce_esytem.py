# E-commerce System with Control Structures

# --- User Database ---
users = {
    "admin": {"password": "admin123", "role": "Admin"},
    "cashier": {"password": "cashier123", "role": "Cashier"},
    "customer": {"password": "customer123", "role": "Customer"}
}

# --- Login System ---
username = input("Enter username: ")
password = input("Enter password: ")

if username in users and users[username]["password"] == password:
    role = users[username]["role"]
    print(f"\nWelcome, {role} {username}!\n")

    # --- E-commerce Calculation ---
    subtotal = float(input("Enter subtotal amount: "))
    coupon_code = input("Enter coupon code (SAVE10, SAVE20, NONE): ").upper()
    location = input("Enter location (UG, KE, TZ): ").upper()

    # Nested conditions for coupon and tax
    if coupon_code == "SAVE10":
        discount = 0.10
    elif coupon_code == "SAVE20":
        discount = 0.20
    else:
        discount = 0.0

    if location == "UG":
        tax_rate = 0.18
    elif location == "KE":
        tax_rate = 0.16
    elif location == "TZ":
        tax_rate = 0.15
    else:
        tax_rate = 0.10

    discount_amount = subtotal * discount
    tax_amount = subtotal * tax_rate
    final_price = subtotal - discount_amount + tax_amount

    print("\n--- Receipt ---")
    print(f"Subtotal: UGX {subtotal:.2f}")
    print(f"Discount ({discount*100}%): UGX {discount_amount:.2f}")
    print(f"Tax ({tax_rate*100}%): UGX {tax_amount:.2f}")
    print(f"Final Price: UGX {final_price:.2f}")

    # Access control
    if role == "Admin":
        print("\nAdmin can access all features.")
    elif role == "Cashier":
        print("\nCashier can process payments and view receipts.")
    elif role == "Customer":
        print("\nCustomer can view prices and make purchases.")

else:
    print("\nInvalid credentials. Access denied.")
