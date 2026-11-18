from abc import ABC
from orders import Order

class User(ABC):
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address


class Customer(User):
    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
        self.cart= Order()

    def view_menu(self, restaurant):
        restaurant.menu.show_menu()

    def add_to_cart(self, restaurant, item_name):
        item = restaurant.menu.find_item(item_name)
        if item:
            if quantity > item.quantity:
                print("Insufficient quantity available.")
            else:
                item.quantity = quantity
                self.cart.add_item(item)
                print("Item added to cart successfully.")
        else:
            print("Item not found in the menu.")

    def view_cart(self):
        print("****Cart****")
        print("Name\t\tPrice\t\tQuantity")
        for item, quantity in self.cart.items.items():
            print(f"{item.name}\t\t{item.price}\t\t{quantity}")
            print(f"Total Price: {self.cart.total_price()}")

    def pay_bill(self):
        print(f"Total{self.cart.total_price()} paid successfully.")
        self.cart.clear_cart()

class Employee(User):
    def __init__(self, name, phone, email, address, age, designation, salary):
        super().__init__(name, phone, email, address)
        self.age = age
        self.designation = designation
        self.salary = salary


# emp = employee("John Doe", "123-456-7890", "john.doe@example.com", "123 Main St", 30, "Manager", 50000)
# print(emp.name)  

class Admin(User):
    def __init__(self, name , phone, email, address):
        super().__init__(name, phone, email, address)

    def add_employee(self, restaurant, employee):
        restaurant.add_employee(employee)

    def view_employee(self, restaurant):
        restaurant.view_employees()

    def add_new_item(self, restaurant, item):
        restaurant.menu.add_menu_item(item) 

    def remove_item(self, restaurant, item_name):
        restaurant.menu.remove_item(item_name)    

    def view_menu(self, restaurant):
        restaurant.menu.show_menu()





# evan_res = Restaurant("Evan's Diner")

# mn = Menu()
# item = FoodItem("Burger", 5.99, 10)
# item2 = FoodItem("Fries", 2.99, 5)
# admin = Admin("evan", "123-456-7890", "evan@example.com", "456 Oak Ave")
# admin.add_new_item(evan_res, item)
# admin.add_new_item(evan_res, item2)

# customer1 = Customer("John Doe", "john.doe@example.com", "123-456-7890", "123 Main St")
# customer1.view_menu(evan_res)

# item_name = input("Enter the name of the item to add to cart: ")
# quantity = int(input("Enter the quantity: "))

# customer1.add_to_cart(evan_res, item_name)
# customer1.view_cart()
