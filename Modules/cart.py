from .cartItem import CartItem
"""
Cart Module

This module contains the Cart class, which manages a customer's
shopping cart in the Mini Store Management System.

Features:
- Add products to the cart
- Remove products from the cart
- Display cart contents
- Calculate the total purchase amount
- Complete the checkout process

The Cart class works with CartItem objects and updates
product stock levels when items are added to or removed
from the cart.
"""


class Cart:

    def __init__(self):
        self.items = []

    def add_item(self, product :str, quantity :int):

        if product.Stock < quantity:
            print("❌ Not enough stock available.")
            return

        item = CartItem(product, quantity)

        self.items.append(item)

        product.Stock -= quantity

        print(f"✅ {quantity} x {product.Name} added to cart.")

    def view_cart(self):

        if len(self.items) == 0:
            print("🛒 Cart is empty.")
            return

        print("\n🛒 Your Cart:")

        for index, item in enumerate(self.items, start=1):

            print(
                f"{index}. "
                f"{item.product.Name} x {item.quantity} "
                f"= ${item.total_price():.2f}"
            )

    def remove_item(self, product_name):

        for item in self.items:

            if item.product.Name.lower() == product_name.lower():

                item.product.Stock += item.quantity

                self.items.remove(item)

                print(f"✅ {product_name} removed from cart.")
                return

        print("❌ Product not found in cart.")

    def get_total(self):

        total = 0

        for item in self.items:
            total += item.total_price()

        return total

    def checkout(self):

        if len(self.items) == 0:
            print("🛒 Cart is empty.")
            return

        print("\n📋 INVOICE")
        print("-------------------------")

        self.view_cart()

        print("-------------------------")
        print(f"💰 Total: ${self.get_total():.2f}")

        self.items.clear()

        print("✅ Checkout completed.")