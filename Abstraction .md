# 🐍 Python OOP: Abstract Class & Method Example

## 🎯 AIM

To create an **abstract class** named `Shape` with an **abstract method** `calculate_area`, and implement this method in two subclasses: `Rectangle` and `Circle`.

---

## 🧠 ALGORITHM

1. **Import ABC module**:
   - Use `from abc import ABC, abstractmethod` to define abstract classes and methods.

2. **Create Abstract Class `Shape`**:
   - Define an abstract method `calculate_area()` with `@abstractmethod`.

3. **Create Subclass `Rectangle`**:
   - Set default values for `length` and `breadth`.
   - Override `calculate_area()` to compute the rectangle area.

4. **Create Subclass `Circle`**:
   - Set default value for `radius`.
   - Override `calculate_area()` to compute the circle area.

5. **Create Objects & Call Methods**:
   - Instantiate `Rectangle` and `Circle`.
   - Call their `calculate_area()` methods.

---

## 💻 Program
```python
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
```

## Output
![Output](abstraction.png)

## Result
Thus, the Python program demonstrating abstraction with an abstract class `Shape` and subclasses `Rectangle` and `Circle` was executed successfully and the output was verified.
