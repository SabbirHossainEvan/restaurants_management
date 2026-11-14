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
        self.employees = []

    def add_employee(self, name , phone, email, address, age, designation, salary):
        new_employee = Employee(name, phone, email, address, age, designation, salary)
        self.employees.append(new_employee)
        print(f"Employee {name} added successfully.")

    def view_employee(self):
        print("List of Employees:")
        for emp in self.employees:
            print(f"Name: {emp.name}, Phone: {emp.phone}, Email: {emp.email}, Address: {emp.address}, Age: {emp.age}, Designation: {emp.designation}, Salary: {emp.salary}")  


ad = Admin("Evan", "987-654-3210", "evan@example.com", "456 Oak Ave")
ad.add_employee("Alice Smith", "555-123-4567", "alice.smith@example.com", "789 Pine Rd", 28, "Developer", 60000)
ad.view_employee()
