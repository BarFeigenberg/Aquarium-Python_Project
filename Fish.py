from Animal import Animal
from Exceptions import InvalidInputException


class Fish(Animal):
    def __init__(self, name, age, x, y, directionH, directionV):
        if directionV != 1 and directionV != 0:
            raise InvalidInputException
        super().__init__(name, age, x, y, directionH)
        self.width = 8
        self.directionV = directionV
        self.type = 'fish'
    def move(self):
        super().move()
        if self.directionV == 1:
            self.y += -1  # up
        else:
            self.y += 1  # down


    def set_directionV(self, directionV):
        self.directionV = directionV

    def get_directionV(self):
        return self.directionV

    def __str__(self):
        pass

    def get_type(self):
        return self.type
