# Day 7 - Task 4: Employee Private Salary

class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print("Salary increased successfully.")
        else:
            print("Error: Salary cannot be decreased.")


employee = Employee(30000)

print("Initial Salary:", employee.get_salary())

employee.set_salary(40000)
print("Updated Salary:", employee.get_salary())

employee.set_salary(25000)
print("Final Salary:", employee.get_salary())