from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

    @abstractmethod
    def calculate_parimeter(self):
        pass


class Square(Shape):
    def __init__(self, a):
        self.a = a

    def calculate_area(self):
        return self.a**2

    def calculate_parimeter(self):
        return 4 * self.a


class Factory:
    def create_shape(self, type):
        if type.lower() == "square":
            a = int(input("Enter the side length of the square (a) : "))
            return Square(a)
        else:
            raise ValueError("Invalid shape type")


def sclient():
    shape_type = input("Enter the type of the shape : ")

    factory = Factory()
    shape = factory.create_shape(shape_type)

    print(f"The Area of the {shape_type} is : {shape.calculate_area():.2f}")
    print(f"The Perimeter of the {shape_type} is : {shape.calculate_parimeter():.2f}")


sclient()
