# Day 8 - Task 1: Inheritance Using Person and Student

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(f"{self.name} is studying {self.course}.")


student = Student("Arshil", 22, "BCA")

print("Name:", student.name)
print("Age:", student.age)
print("Course:", student.course)

student.study()