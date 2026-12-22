
# ------------------------------------------
# Python OOP Project: Employee Management System
# ------------------------------------------

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)



class Employee(Person):

    def __init__(self, name, age, employee_id=None, salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_i
        
    def get_employee_id(self):
    
    
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    
    def get_salary(self):
        return self.__salary

    
    def set_salary(self, salary):
        self._
    def display(self):
        super().display()
        print("Employee ID:", self.__employee_id)
        print("Salary: $", self.__salary)

    
    def __del__(self):
        pass


class Manager(Employee):

    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

   
    def display(self):
        print("Manager Details:")
        super().display()
        print("Department:", self.department)


class Developer(Employee):

    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

  
    def display(self):
        print("Developer Details:")
        super().display()
        print("Programming Language:", self.programming_language)


persons = []
employees = []
managers = []


while True:

    print("\n--- Python OOP Project: Employee Management System ---")

    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    
    if choice == "1":

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        person = Person(name, age)
        persons.append(person)

        print("\nPerson created with name:", name, "and age:", age)

    
    elif choice == "2":

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        employee = Employee(name, age, employee_id, salary)
        employees.append(employee)

        print("\nEmployee created with name:", name,
              ", age:", age,
              ", ID:", employee_id,
              ", and salary: $", salary)

    # Create Manager
    elif choice == "3":

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        manager = Manager(name, age, employee_id, salary, department)
        managers.append(manager)

        print("\nManager created with name:", name,
              ", age:", age,
              ", ID:", employee_id,
              ", salary: $", salary,
              ", and department:", department)

    
    elif choice == "4":

        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        detail_choice = input("Enter your choice: ")

        if detail_choice == "1":

            if persons:
                for person in persons:
                    print("\nPerson Details:")
                    person.display()
            else:
                print("No Person details available.")

        elif detail_choice == "2":

            if employees:
                for employee in employees:
                    print("\nEmployee Details:")
                    employee.display()
            else:
                print("No Employee details available.")

        elif detail_choice == "3":

            if managers:
                for manager in managers:
                    manager.display()
            else:
                print("No Manager details available.")

        else:
            print("Invalid choice!")

  
    elif choice == "5":

        print("\nExiting the system. All resources have been freed.")
        print("\nGoodbye!")
        break

    else:
        print("\nInvalid choice! Please try again.")