from .product import Product

"""
Store Module

This module contains the Store class, which manages
all products available in the Mini Store Management System.

The Store class is responsible for:
- Adding new products
- Displaying available products
- Searching for products by name

Products are stored in a collection and can be
accessed by both managers and customers.
"""

class Store :
    def __init__ (self):
        self.product = []

    def add_product (self,name :str , price: float , stock : int):
        
        product = Product (name,price,stock)
        self.product.append(product)

        print(
            f"✅ Product added: {product.Name} \n"
            f"{product.Price} (Stock: {product.Stock})"
        )

        



    def list_products(self):
        if len(self.product) == 0:
            print("❌ No products available.")
            return

        else:
            print("Available products: ")

        for i , product in enumerate(self.product , start= 1):
            print(
                f"[{i}] {product.Name} - "
                f"${product.Price:.2f} "
                f"(Stock: {product.Stock})\n"
            )



        


    def find_product(self, name: str):

        for product in self.product:

            if product.Name.lower() == name.lower():
                return product

        return None

     

        