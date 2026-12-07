# Day 8 - Task 5: Multilevel Inheritance

class Vehicle:

    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):

    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model


class SportsCar(Car):

    def __init__(self, brand, model, speed):
        super().__init__(brand, model)
        self.speed = speed

    def display_info(self):
        print("Sports Car Information")
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Maximum Speed:", self.speed, "km/h")


car = SportsCar("Ferrari", "SF90", 340)

car.display_info()