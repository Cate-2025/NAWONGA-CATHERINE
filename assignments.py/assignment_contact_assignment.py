# name_contact_assignment.py

import re

class ContactManager:
    def __init__(self):
        self.contacts = {}  # store contacts as {name: {"phone":..., "email":...}}

    # --- Validation Helpers ---
    def validate_phone(self, phone):
        # Allow digits, +, and hyphens
        if re.fullmatch(r"[0-9+\-]+", phone):
            return True
        print("Error: Phone number must contain only digits, '+' or hyphens.")
        return False

    def validate_email(self, email):
        if email == "" or ("@" in email and "." in email):
            return True
        print("Error: Invalid email format.")
        return False

    # --- CRUD Operations ---
    def add_contact(self, name, phone, email=""):
        if not self.validate_phone(phone) or not self.validate_email(email):
            return
        if name in self.contacts:
            print("Error: Contact already exists.")
            return
        self.contacts[name] = {"phone": phone, "email": email}
        print(f"Contact '{name}' added successfully.")

    def view_contact(self, name):
        if name in self.contacts:
            self.display_contact(name, self.contacts[name])
        else:
            print("Contact not found.")

    def update_contact(self, name, phone=None, email=None):
        if name not in self.contacts:
            print("Contact not found.")
            return
        if phone and not self.validate_phone(phone):
            return
        if email and not self.validate_email(email):
            return
        if phone:
            self.contacts[name]["phone"] = phone
        if email:
            self.contacts[name]["email"] = email
        print(f"Contact '{name}' updated successfully.")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact '{name}' deleted.")
        else:
            print("Contact not found.")

    # --- Search ---
    def search_contacts(self, keyword):
        results = []
        for name, info in self.contacts.items():
            if (keyword.lower() in name.lower() or
                keyword in info["phone"] or
                keyword.lower() in info["email"].lower()):
                results.append((name, info))
        if results:
            print("\nSearch Results:")
            for name, info in results:
                self.display_contact(name, info)
        else:
            print("No contacts found.")

    # --- Display Helper ---
    def display_contact(self, name, info):
        print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")

    def list_all_contacts(self):
        if not self.contacts:
            print("No contacts available.")
            return
        print("\nAll Contacts:")
        for name, info in self.contacts.items():
            self.display_contact(name, info)


# --- CLI Menu ---
def main():
    manager = ContactManager()
    while True:
        print("\n=== Contact Manager Menu ===")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Search Contacts")
        print("6. List All Contacts")
        print("7. Exit")
        choice = input("Choose an option (1-7): ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email (optional): ")
            manager.add_contact(name, phone, email)
        elif choice == "2":
            name = input("Enter name to view: ")
            manager.view_contact(name)
        elif choice == "3":
            name = input("Enter name to update: ")
            phone = input("Enter new phone (leave blank to skip): ")
            email = input("Enter new email (leave blank to skip): ")
            manager.update_contact(name, phone if phone else None, email if email else None)
        elif choice == "4":
            name = input("Enter name to delete: ")
            manager.delete_contact(name)
        elif choice == "5":
            keyword = input("Enter search keyword (name/phone/email): ")
            manager.search_contacts(keyword)
        elif choice == "6":
            manager.list_all_contacts()
        elif choice == "7":
            print("Exiting Contact Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
