from .store import Store

"""
User Module

This module contains the user-related classes used in
the Mini Store Management System.

Classes:
- User: Base class for all users.
- StoreManager: Represents the store manager and handles
  manager authentication.
- Customer: Represents a customer entering the store.

These classes provide the functionality required for
user interaction and access control within the system.
"""

class StoreManager:

    def __init__(self):
        self.username = "admin"
        self.password = "1234"

    def login(self) -> bool:

        print("\n--------------------------------")
        print("🔐 Store Manager Login")
        print("--------------------------------\n")

        username = input("Username: ")
        password = input("Password: ")

        if username == self.username and password == self.password:
            print("\n✅ Login successful! Welcome, Manager.")
            return True

        print("\n❌ Login failed! Please try again.")
        return False


class Customer:

    def enter_store(self):

        print("--------------------")
        print("🛍️ CUSTOMER PORTAL")
        print("--------------------")

        customer_username = input("Username: ")
        customer_password = input("Password: ")

        print(f"Hello, dear {customer_username}!")
        