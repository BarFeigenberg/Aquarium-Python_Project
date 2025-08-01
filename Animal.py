from abc import ABC, abstractmethod
from Exceptions import InvalidInputException


class Animal(ABC):
    def __init__(self, name, age, x, y, directionH):
        if type(name) != str or name == '':
            raise InvalidInputException
        if type(age)!= int:
            raise InvalidInputException
        if not (0 < age < 120):
            raise InvalidInputException
        if directionH != 1 and directionH != 0:
            raise InvalidInputException
        if type(x) != int or x < 0:
            raise InvalidInputException
        if type(y) != int or y < 0:
            raise InvalidInputException
        self.food = 10
        self.name = name
        self.age = age
        self.x = x
        self.y = y
        self.directionH = directionH
        self.width = 0
        self.height = 0

    @abstractmethod
    def __str__(self):
        pass


    @abstractmethod
    def get_animal(self):
        pass


    def get_position(self):
        return (self.x,self.y)

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def dec_food(self):
        self.food -= 1

    def add_food(self, amount):
        self.food += amount

    def inc_age(self):
        self.age += 1

    def move(self):
        if self.directionH == 1: #to the right
            self.x += 1
        else:
            self.x += -1 #to the left

    def get_directionH(self):
        return self.directionH
    def set_directionH(self, directionH):
        self.directionH = directionH

    def starvation(self):
        if self.food == 0:
            print(f'{self.name} died at the age of {self.age} years because it ran out of food.')
            return True
        else:
            return False

    def die(self):
        if self.age > 119:
            print(f'{self.name} died in a good health.')
            return True
        else:
            return False

    def get_size(self):
        return (self.width, self.height)
