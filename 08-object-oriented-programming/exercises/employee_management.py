# Create a parent class
class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_information(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


# Create a child class
class Manager(Employee):

    def __init__(self, name, employee_id, salary, department):
        # Call the parent class constructor
        super().__init__(name, employee_id, salary)

        self.department = department

    # Display manager information
    def display_information(self):
        super().display_information()
        print("Department:", self.department)


# Create an employee object
employee1 = Employee("Rahim", 101, 30000)

# Create a manager object
manager1 = Manager("Karim", 102, 60000, "Engineering")

# Display information
employee1.display_information()

print()

manager1.display_information()


# Explanation:
# 1. Employee is the parent class.
# 2. Manager is the child class.
# 3. Employee stores common employee information.
# 4. Manager inherits from Employee.
# 5. The Manager constructor receives an additional department parameter.
# 6. super() is used to call a method from the parent class.
# 7. super().__init__() initializes the parent's attributes.
# 8. Manager also has its own department attribute.
# 9. Manager defines its own display_information() method.
# 10. super().display_information() calls the parent's display method.
# 11. The Manager method then displays the department.
# 12. This exercise demonstrates inheritance and method overriding.