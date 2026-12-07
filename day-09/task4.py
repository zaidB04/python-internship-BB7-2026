# Day 9 - Task 4: Point Class Using __eq__ and __str__

class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented

        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"


point1 = Point(10, 20)
point2 = Point(10, 20)
point3 = Point(15, 25)

print("Point 1:", point1)
print("Point 2:", point2)
print("Point 3:", point3)

print("Point 1 == Point 2:", point1 == point2)
print("Point 1 == Point 3:", point1 == point3)