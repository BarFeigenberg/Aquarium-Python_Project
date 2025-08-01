from Fish import Fish
class Scalar(Fish):
    def __init__(self, name, age, x, y, directionH, directionV):
        super().__init__(name, age, x, y, directionH, directionV)
        self.height = 5

    def __str__(self):
        return f'The scalar {self.name} is {self.age} years old and has {self.food} food.'
    def get_animal(self):
        scalar_left = [[" ", " ", "*", "*", "*", "*", "*", "*"],
                       [" ", "*", "*", "*", " ", " ", " ", " "],
                       ["*", "*", "*", "*", "*", "*", " ", " "],
                       [" ", "*", "*", "*", " ", " ", " ", " "],
                       [" ", " ", "*", "*", "*", "*", "*", "*"]]

        scalar_right = [["*", "*", "*", "*", "*", "*", " ", " "],
                        [" ", " ", " ", " ", "*", "*", "*", " "],
                        [" ", " ", "*", "*", "*", "*", "*", "*"],
                        [" ", " ", " ", " ", "*", "*", "*", " "],
                        ["*", "*", "*", "*", "*", "*", " ", " "]]

        if self.directionH == 1:
            return scalar_right
        else:
            return scalar_left

    def __repr__(self):
        scalar_left_str = ('  ******\n ***     \n******  \n ***    \n  ******')
        scalar_right_str = '******  \n    ****\n  ******\n    ****\n******  '
        if self.directionH == 1:
            return scalar_right_str
        else:
            return scalar_left_str


    def get_size(self):
        return (self.width, self.height)


