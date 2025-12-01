import math

class Shape:
    def __init__(self, a, b=0):
        self.a = a
        self.b = b
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        print(self.a * self.b)

class Triangle(Shape):
    def area(self):
        print(0.5 * self.a * self.b)

class Circle(Shape):
    def area(self):
        print(math.pi * (self.a ** 2))

rect = Rectangle(10, 5)
rect.area()

tri = Triangle(10, 5)
tri.area()

circ = Circle(10)
circ.area()