# Day 7 - Task 6: Rectangle Equality Using __eq__

class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented

        return self.area == other.area


rectangle1 = Rectangle(10, 5)
rectangle2 = Rectangle(25, 2)
rectangle3 = Rectangle(10, 10)

print("Rectangle 1 Area:", rectangle1.area)
print("Rectangle 2 Area:", rectangle2.area)
print("Rectangle 3 Area:", rectangle3.area)

print("Rectangle 1 == Rectangle 2:", rectangle1 == rectangle2)
print("Rectangle 1 == Rectangle 3:", rectangle1 == rectangle3)