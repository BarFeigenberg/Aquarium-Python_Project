from Crab import Crab
class Shrimp(Crab):
    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.height = 3

    def __str__(self):
        return f'The shrimp {self.name} is {self.age} years old and has {self.food} food.'
    def get_animal(self):
        shrimp_left = [["*", " ", "*", " ", " ", " ", " "],
                       [" ", "*", "*", "*", "*", "*", "*"],
                       [" ", " ", "*", " ", "*", " ", " "]]
        shrimp_right = [[" ", " ", " ", " ", "*", " ", "*"],
                        ["*", "*", "*", "*", "*", "*", " "],
                        [" ", " ", "*", " ", "*", " ", " "]]
        if self.directionH == 1:
            return shrimp_right
        else:
            return shrimp_left

    def __repr__(self):
        shrimp_left_str = '* *   \n ******\n  * *  '

        shrimp_right_str = '     * *\n****** \n  * *  '
        if self.directionH == 1:
            return shrimp_right_str
        else:
            return shrimp_left_str

    def get_size(self):
        return (self.width, self.height)

