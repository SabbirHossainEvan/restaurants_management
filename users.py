from abc import ABC

class User(ABC):
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address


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

mn = Menu()
item1 = FoodItem("Burger", 5.99, 10)
mn.add_menu_item(item1)
mn.show_menu() 
