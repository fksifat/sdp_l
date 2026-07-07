from abc import ABC, abstractmethod

# step-1: Abstract class or Interface
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass


# step-2: Create Concrete Classes
class Rectangle(Shape):
    def draw(self):
        print("Draw Rectangle")

class Circle(Shape):
    def draw(self):
        print("Draw Circle")

class Triangle(Shape):
    def draw(self):
        print("Draw Triangle")


# step-3: Create Factory
class ShapeFactory:
    def getShape(self, name):
        if name.lower() == "rectangle":
            return Rectangle()
        elif name.lower() == "circle":
            return Circle()
        elif name.lower() == "triangle":
            return Triangle()
        else:
            return None


# Step-4: Client Code
factory = ShapeFactory()

shape1 = factory.getShape("circle")
shape1.draw()

shape2 = factory.getShape("rectangle")
shape2.draw()

shape3 = factory.getShape("triangle")
shape3.draw()

"""
Output:
    Draw Circle
    Draw Rectangle
    Draw Triangle
"""
