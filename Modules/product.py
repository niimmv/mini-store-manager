"""
Product Module

This module contains the Product class, which represents
a product available in the Mini Store Management System.

Each product has:
- A name
- A price
- A stock quantity

Product objects are stored in the Store and can be
added to customer shopping carts.
"""




class Product :
    def __init__ (self,Name : str ,Price : float, Stock : int ):
        self.Name = Name
        self.Price = Price
        self.Stock = Stock