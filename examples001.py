#### create an employee pay roll system where:
## employee id is are stored in array,,
# ,employee details  are stored in dictionary ,, 
# class employee calcualate salary ,
# ,function calculate allowance and deduction  ,
# ,handle invalid salary entry through  exception ,
# ,  display final salary report

# Employee Payroll System

class SalaryError(Exception):
    pass

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        allowance = self.salary * 0.20
        deduction = self.salary * 0.10
        final_salary = self.salary + allowance - deduction
        return final_salary

emp_ids = []
employees = {}

try:
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Basic Salary: "))

    if salary < 0:
        raise SalaryError("Invalid Salary!")

    emp = Employee(emp_id, name, salary)

    emp_ids.append(emp_id)
    employees[emp_id] = {"Name": name, "Salary": salary}

    print("\n----- Salary Report -----")
    print("Employee ID:", emp.emp_id)
    print("Employee Name:", emp.name)
    print("Basic Salary:", emp.salary)
    print("Allowance:", emp.salary * 0.20)
    print("Deduction:", emp.salary * 0.10)
    print("Final Salary:", emp.calculate_salary())

except SalaryError as e:
    print(e)