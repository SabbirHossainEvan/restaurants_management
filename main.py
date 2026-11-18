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
        print(f"Welcome {customer.name}!!")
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


def admin_menu():
    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    email = input("Enter your email: ")
    address = input("Enter your address: ")
    admin = Admin(name=name, phone=phone, email=email, address=address)

    while True:
        print(f"Welcome {admin.name}!!")
        print("1. Add New Item to Menu")
        print("2. Add New Employee")
        print("3. View Employees")
        print("4. View Items in Menu")
        print("5. delete item from menu")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            item_name = input("Enter the name of the item to add to menu: ")
            item_price = float(input("Enter the price: "))
            item_quantity = int(input("Enter the quantity: "))
            item = FoodItem(name=item_name, price=item_price, quantity=item_quantity)
            admin.add_new_item(evan_res, item)
        elif choice == '2':
            name = input("Enter the name of the employee to add: ")
            phone = input("Enter the phone number of the employee: ")
            email = input("Enter the email of the employee: ")
            address = input("Enter the address of the employee: ")
            age = int(input("Enter the age of the employee: "))
            designation = input("Enter the designation of the employee: ")
            salary = float(input("Enter the salary of the employee: "))
            employee = Employee(name=name, phone=phone, email=email, address=address, age=age, designation=designation, salary=salary)
            admin.add_employee(evan_res, employee)
        elif choice == '3':
            admin.view_employee(evan_res)
        elif choice == '4':
            admin.view_menu(evan_res)
        elif choice == '5':
            item_name = input("Enter the name of the item to remove from menu: ")
            admin.remove_item(evan_res, item_name)
        elif choice == '6':
            break
        else:
            print("Invalid choice. Please try again.")


while True:
    print("Welcome to Evan's Diner!")
    print("1. Customer")
    print("2. Admin")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        customer_menu()
    elif choice == '2':
        admin_menu()
    elif choice == '3':
        break
    else:
        print("Invalid choice. Please try again.")