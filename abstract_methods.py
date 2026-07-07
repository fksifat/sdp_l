from abc import ABC, abstractmethod

class Vehical(ABC):
    def __init__(self, brand, name):
        self.brand = brand
        self.name = name

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehical):
    def start(self):
        return f"{self.name} is Starting."

    def stop(self):
        return f"{self.name} is stopping."


car = Car("Toyota", "Crawn")
print(car.start())
print(car.stop())

"""
Output:
    Crawn is Starting.
    Crawn is stopping.
"""
