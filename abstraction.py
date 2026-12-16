from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):
    length = 5
    breadth = 3

    def calculate_area(self):
        print("Rectangle area:", self.length * self.breadth)


class Circle(Shape):
    radius = 4

    def calculate_area(self):
        print("Circle area:", math.pi * self.radius * self.radius)


rect = Rectangle()
circ = Circle()
rect.calculate_area()
circ.calculate_area()
