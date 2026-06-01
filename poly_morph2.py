from abc import ABC , abstractmethod

class Animal(ABC):
    @abstractmethod
    def move(self):
        pass
# Child class
class Human(Animal):
    def move(self):
        print("I can walk and run")

# Child class 2
class Lion(Animal):
    def move(self):
        print("I can roar")        

obj_human = Human()
obj_lion = Lion()      
obj_human.move()
obj_lion.move()

