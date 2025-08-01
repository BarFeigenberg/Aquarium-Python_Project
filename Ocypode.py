from Crab import Crab
class Ocypode(Crab):
    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.height = 4

    def __str__(self):
        return f'The ocypode {self.name} is {self.age} years old and has {self.food} food.'
    def get_animal(self):
        ocypode_list = [[" ", "*", " ", " ", " ", "*", " "],
                   [" ", " ", "*", "*", "*", " ", " "],
                   ["*", "*", "*", "*", "*", "*", "*"],
                   ["*", " ", " ", " ", " ", " ", "*"]]
        return ocypode_list

    def __repr__(self):
        ocypode_str = ' *   * \n  ***   \n*******\n*     *'
        return ocypode_str


    def get_size(self):
        return (self.width, self.height)
