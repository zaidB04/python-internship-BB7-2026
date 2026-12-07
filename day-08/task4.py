# Day 8 - Task 4: Duck Typing

class Bird:

    def fly(self):
        print("Bird is flying using its wings.")


class Airplane:

    def fly(self):
        print("Airplane is flying using its engines.")


class Drone:

    def fly(self):
        print("Drone is flying using its propellers.")


def start_flying(obj):
    obj.fly()


bird = Bird()
airplane = Airplane()
drone = Drone()

start_flying(bird)
start_flying(airplane)
start_flying(drone)