"""
Mini Store Management System

This is the main entry point of the application.

The program allows users to interact with the store
based on their role:

1. Store Manager
   - Log in to the system
   - Add products to the store inventory

2. Customer
   - View available products
   - Add products to the shopping cart
   - Remove products from the shopping cart
   - View cart contents
   - Complete the checkout process

3. Exit
   - Close the application

This application demonstrates the use of
Object-Oriented Programming (OOP) concepts such as:
- Classes and Objects
- Inheritance
- Encapsulation
- Modular Programming
"""





from Modules.user import StoreManager, Customer
from Modules.product import Product
from Modules.store import Store
from Modules.cartItem import CartItem
from Modules.cart import Cart

print("=================================\n🛍️   MINI STORE MANAGEMENT SYSTEM\n=================================\n")
manager = StoreManager()
customer = Customer()
store = Store()
cart = Cart()

while True:  
    user_role = input("👋 Welcome! Please select your role: \n1. Store Manager\n2. Customer\n3. Exit Program\nEnter choice: ")



    if user_role == "1":
        if manager.login():            
            print("\n--------------------------------\n📦 Add Products\n--------------------------------")
            while True:
                

                product_name = input("Enter product name (or 'done' to finish): ")
                if product_name.lower() == "done" :
                    print("Returning to main menu...\n")
                    break 
                product_price = float(input("Enter product price: "))
                product_quantity = int(input("Enter product stock quantity: "))
                
                store.add_product(
                    product_name,
                    product_price,
                    product_quantity
                )
                    

    elif user_role == "2":

        
        customer.enter_store()

        while True:

            store.list_products()

            costumer_action = int(input(
                "What would you like to do?\n"
                "1. Add item to cart\n"
                "2. Remove item from cart\n"
                "3. View cart\n"
                "4. Checkout\n"
                "5. Return to main menu\n"
            ))

            if costumer_action == 1:

                product_name = input("Enter product name: ")
                quantity = int(input("Enter quantity: "))

                product = store.find_product(product_name)

                if product:
                    cart.add_item(product, quantity)
                else:
                    print("❌ Product not found.")

            elif costumer_action == 2:

                product_name = input("Enter product name to remove: ")

                cart.remove_item(product_name)

            elif costumer_action == 3:

                cart.view_cart()

            elif costumer_action == 4:

                cart.checkout()

            elif costumer_action == 5:

                break
            else:
                print("❌ Invalid choice.")

            
            

    elif user_role == "3":

        print("👋 Goodbye!")
        break  
    else:

        print("❌ Invalid choice")