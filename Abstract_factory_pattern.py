from abc import ABC, abstractmethod


# --> Step-1: Interface
class FlatShape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class SolidShape(ABC):
    @abstractmethod
    def volume(self):
        pass

    @abstractmethod
    def surface_area(self):
        pass


# --> step-2: Concrete Implementation
class Circle2D(FlatShape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14159 * self.r**2

    def perimeter(self):
        return 2 * 3.14159 * self.r


class Square2D(FlatShape):
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a**2

    def perimeter(self):
        return 4 * self.a


class Sphere3D(SolidShape):
    def __init__(self, r):
        self.r = r

    def volume(self):
        return (4 / 3) * 3.14159 * self.r**3

    def surface_area(self):
        return 4 * 3.14159 * self.r**2


class Cude3D(SolidShape):
    def __init__(self, a):
        self.a = a

    def volume(self):
        return self.a**3

    def surface_area(self):
        return 6 * self.a**2


# --> step-3: Abstract Factory
class ShapeFactory(ABC):
    @abstractmethod
    def create_flat_shape(self):
        pass

    @abstractmethod
    def create_solid_shape(self):
        pass


# --> step-4: Concrete Factory
class CircleSphereFactory(ShapeFactory):
    def create_flat_shape(self):
        r = int(input("Enter the radius of the circle: "))
        return Circle2D(r)

    def create_solid_shape(self):
        r = int(input("Enter the radius of the sphere: "))
        return Sphere3D(r)


class SquareCubeFactory(ShapeFactory):
    def create_flat_shape(self):
        a = int(input("Enter the side length of the square: "))
        return Square2D(a)

    def create_solid_shape(self):
        a = int(input("Enter the side length of the cube: "))
        return Cude3D(a)


class Factory:
    def create_factory(self, shape_type):
        if shape_type.lower() == "circle":
            return CircleSphereFactory()
        elif shape_type.lower() == "square":
            return SquareCubeFactory()
        else:
            raise ValueError("Invalid shape type")


# --> step-5: Client
def client():
    factory = Factory()
    shape_type = input("Enter the shape type (circle/square) : ")
    factory = factory.create_factory(shape_type)

    dimention_type = input("Enter the Dimention type (flat/solid) : ")

    if dimention_type.lower() == "flat":
        shape = factory.create_flat_shape()
        print(f"Area of flat shape : {shape.area():.2f}")
        print(f"Perimeter of flat shape : {shape.perimeter():.2f}")
    elif dimention_type.lower() == "solid":
        shape = factory.create_solid_shape()
        print(f"Volume of solid shape : {shape.volume():.2f}")
        print(f"Surface area of solid shape : {shape.surface_area():.2f}")
    else:
        raise ValueError("Invalid dimention type.")


client()
