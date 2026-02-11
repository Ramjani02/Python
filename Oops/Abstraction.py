#Abstraction--------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#Example 1:
from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog(animal):
    def sound(self):
        print("dog says wooff wooff")
d=dog()
d.sound()

#Example 2:
from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        print("vehicle 1")
        print("vehicle 2")
class car(vehicle):
    def start(self):
        super().start()
        print("Labohini  car 1")
        print("Lamgohini car 2")
c=car()
c.start()
