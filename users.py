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
        
         

class Restaurant:
    def __init__(self, name):
        self.name = name
        self.employees = []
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

ad = Admin("Evan", "987-654-3210", "evan@example.com", "456 Oak Ave")
ad.add_employee("Alice Smith", "555-123-4567", "alice.smith@example.com", "789 Pine Rd", 28, "Developer", 60000)
ad.view_employee()
