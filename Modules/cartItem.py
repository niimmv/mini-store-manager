"""
CartItem Module

This module contains the CartItem class, which represents
a single item in a customer's shopping cart.

Each CartItem stores:
- A Product object
- The quantity selected by the customer

It also provides functionality to calculate the total
price of the item based on the product price and quantity.
"""


class CartItem :
    def __init__ (self,product :str,quantity : int):
        self.product = product
        self.quantity = quantity

    def total_price(self):
        return self.product.Price * self.quantity

