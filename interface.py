from abc import ABC, abstractmethod

# -- Creating an interface-like structure using abstract base class
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

    @abstractmethod
    def calculate_perimeter(self):
        pass


# -- Implementing the interface in a class
class Square(Shape):
    def __init__(self, size):
        self.size = size

    def calculate_area(self):
        return self.size**2

    def calculate_perimeter(self):
        return self.size * 4


n = int(input("Enter n : "))

# -- Creating instances and using the methods
square = Square(n)
print(f"Area: {square.calculate_area()}")
print(f"Perimeter: {square.calculate_perimeter()}")

"""
Input :	n=10
Output :
    Area : 100
    Perimeter :	40
"""
