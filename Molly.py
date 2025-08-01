from Fish import Fish
class Molly(Fish):
    def __init__(self, name, age, x, y, directionH, directionV):
        super().__init__(name, age, x, y, directionH, directionV)
        self.height = 3

    def __str__(self):
        return f'The molly {self.name} is {self.age} years old and has {self.food} food.'
    def get_animal(self):
        molly_left = [[" ", "*", "*", "*", "*", " ", " ", "*"],
                      ["*", "*", "*", "*", "*", "*", "*", "*"],
                      [" ", "*", "*", "*", "*", " ", " ", "*"]]

        molly_right = [["*", " ", " ", "*", "*", "*", "*", " "],
                       ["*", "*", "*", "*", "*", "*", "*", "*"],
                       ["*", " ", " ", "*", "*", "*", "*", " "]]
        if self.directionH == 1:
            return molly_right
        else:
            return molly_left

    def __repr__(self):
        molly_left_str = ' ***** *\n********\n ***** *'
        molly_right_str = '*  ***** \n********\n*  ***** '
        if self.directionH == 1:
            return molly_right_str
        else:
            return molly_left_str

    def get_size(self):
        return (self.width, self.height)
