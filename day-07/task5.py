# Day 7 - Task 5: Temperature Properties

class Temperature:

    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError(
                "Temperature cannot be below -273.15 Celsius."
            )
        self.__celsius = value

    @property
    def kelvin(self):
        return self.__celsius + 273.15


temperature = Temperature(25)

print("Celsius:", temperature.celsius)
print("Kelvin:", temperature.kelvin)

print("\nUpdating Temperature:")
temperature.celsius = 100

print("Updated Celsius:", temperature.celsius)
print("Updated Kelvin:", temperature.kelvin)

print("\nTesting Invalid Temperature:")

try:
    temperature.celsius = -300
except ValueError as error:
    print("Error:", error)