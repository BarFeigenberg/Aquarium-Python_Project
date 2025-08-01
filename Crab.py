from Animal import Animal
class Crab(Animal):
    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.width = 7
        self.type = 'crab'


    def __str__(self):
        pass

    def get_type(self):
        return self.type
