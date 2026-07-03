##3  EMPLOYEE PYROLL SYSTEM 

class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

    def display_details(self):
        print("\nEmployee ID :", self.emp_id)
        print("Name        :", self.name)
        print("Salary      :", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, basic_salary, bonus):
        super().__init__(emp_id, name, basic_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.basic_salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hours_worked, hourly_rate):
        self.emp_id = emp_id
        self.name = name
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

    def display_details(self):
        print("\nEmployee ID :", self.emp_id)
        print("Name        :", self.name)
        print("Hours Worked:", self.hours_worked)
        print("Hourly Rate :", self.hourly_rate)
        print("Salary      :", self.calculate_salary())


employees = []

while True:
    print("\n===== EMPLOYEE PAYROLL SYSTEM =====")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Display All Employees")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        salary = float(input("Enter Basic Salary: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(emp_id, name, salary, bonus)
        employees.append(emp)

        print("Full-Time Employee Added Successfully!")

    elif choice == "2":
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        hours = int(input("Enter Hours Worked: "))
        rate = float(input("Enter Hourly Rate: "))

        emp = PartTimeEmployee(emp_id, name, hours, rate)
        employees.append(emp)

        print("Part-Time Employee Added Successfully!")

    elif choice == "3":
        if not employees:
            print("No employees found.")
        else:
            print("\n------ Employee Details ------")
            for emp in employees:
                emp.display_details()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")