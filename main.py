from food_item import FoodItem
from menu import Menu
from restaurant import Restaurant
from orders import Order
from users import Customer, Employee, Admin


evan_res = Restaurant("Evan's Diner")
def customer_menu():
    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    email = input("Enter your email: ")
    address = input("Enter your address: ")
    customer = Customer(name=name, phone=phone, email=email, address=address)

    while True:
        print("\nCustomer {customer.name}!!")
        print("1. View Menu")
        print("2. Add Item to Cart")
        print("3. View Cart")
        print("4. pay for order")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            customer.view_menu(evan_res)
        elif choice == '2':
            item_name = input("Enter the name of the item to add to cart: ")
            quantity = int(input("Enter the quantity: "))
            customer.add_to_cart(evan_res, item_name)
        elif choice == '3':
            customer.view_cart()
        elif choice == '4':
            customer.pay_bill()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")