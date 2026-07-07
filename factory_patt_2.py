from abc import ABC, abstractmethod


# ----> Step-1: Create Interface
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

    @abstractmethod
    def calculate_perimeter(self):
        pass


# ----> Step-2: Create Concrete Classes
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * (self.radius**2)

    def calculate_perimeter(self):
        return 2 * 3.14159 * self.radius


class Square(Shape):
    def __init__(self, size):
        self.size = size

    def calculate_area(self):
        return self.size**2

    def calculate_perimeter(self):
        return 4 * self.size


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)


# ----> Step-3: Create Factory
class ShapeFactory:
    def create_shape(self, type):
        if type.lower() == "circle":
            radius = int(input("Enter Radius of the Circle (r) : "))
            return Circle(radius)
        elif type.lower() == "square":
            size = int(input("Enter the side length of the square (a) : "))
            return Square(size)
        elif type.lower() == "rectangle":
            l = int(input("Enter the length of the Rectangular (l) : "))
            w = int(input("Enter the width of the Rectangular (w) : "))
            return Rectangle(l, w)
        else:
            return None


# ----> Step-4: Client Code
def shape_client():
    factory = ShapeFactory()
    shape_type = input("Enter the name of the shape : ")
    shape = factory.create_shape(shape_type)

    print(f"The Area of the Shape is : {shape.calculate_area():.2f}")
    print(f"The Perimeter of the Shape is : {shape.calculate_perimeter():.2f}")


shape_client()

"""
Output:
    Enter the name of the shape : circle
    Enter Radius of the Circle (r) : 5
    The Area of the Shape is : 78.54
    The Perimeter of the Shape is : 31.42
"""
