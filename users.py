from abc import ABC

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


class Order:
    def __init__(self) -> None:
        self.items = {}

    def add_item(self, item):
        if item in self.items:
            self.items[item] += item.quantity
        else:
            self.items[item] = item.quantity

    def remove_item(self, item):
        if item in self.items:
            del self.items[item]

    def total_price(self):
        return sum(item.price * quantity for item, quantity in self.items.items())

    def clear_cart(self):
        self.items = {}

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
         

class Restaurant:
    def __init__(self, name):
        self.name = name
        self.employees = []
        self.menu = Menu()

    def add_employee(self, employee):
        self.employees.append(employee)


class Menu:
    def __init__(self):
        self.items = []

    def add_menu_item(self, item):
        self.items.append(item)    

    def find_item(self, item_name):
        for item in self.items:
            if item.name.lower() == item_name.lower():
                return item
        return None

    def remove_item(self, item_name):
        item = self.find_item(item_name)
        if item:
            self.items.remove(item)
            print("Item removed successfully.")
        else:
            print("Item not found.")

    def show_menu(self): 
        print("****Menu****")  
        print("Name\t\tPrice\t\tQuantity")  
        for item in self.items:
            print(f"{item.name}\t\t{item.price}\t\t{item.quantity}")


class FoodItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity



evan_res = Restaurant("Evan's Diner")

mn = Menu()
item = FoodItem("Burger", 5.99, 10)
item2 = FoodItem("Fries", 2.99, 5)
admin = Admin("evan", "123-456-7890", "evan@example.com", "456 Oak Ave")
admin.add_new_item(evan_res, item)
admin.add_new_item(evan_res, item2)

customer1 = Customer("John Doe", "john.doe@example.com", "123-456-7890", "123 Main St")
customer1.view_menu(evan_res)

item_name = input("Enter the name of the item to add to cart: ")
quantity = int(input("Enter the quantity: "))

customer1.add_to_cart(evan_res, item_name)
customer1.view_cart()
