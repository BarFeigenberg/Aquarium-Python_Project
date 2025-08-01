import copy
from Ocypode import Ocypode
from Shrimp import Shrimp
from Scalar import Scalar
from Molly import Molly
from Exceptions import TooSmallAquariumSize, InvalidInputException, InvalidAnimalType, NotAvailablePlace


class Aquarium():
    def __init__(self, aqua_width, aqua_height):
        if type(aqua_width) != int:
            raise InvalidInputException
        elif aqua_width < 40:
            raise TooSmallAquariumSize
        if type(aqua_height) != int:
            raise InvalidInputException
        elif aqua_height < 25:
            raise TooSmallAquariumSize
        self.aqua_width = aqua_width
        self.aqua_height = aqua_height
        self.step = 0
        self.animals = []
        self.board = self.generate_board(aqua_width, aqua_height)

    def generate_board(self, x, y):
        newboard = []
        for i in range(y):
            newboard.append([])
            if i == y - 1:
                newboard[i].append('\\')
                for j in range(x - 2):
                    newboard[i].append('_')
                newboard[i].append('/')
            else:
                newboard[i].append('|')
                if i == 2:
                    for j in range(x - 2):
                        newboard[i].append('~')
                else:
                    for j in range(x - 2):
                        newboard[i].append(' ')
                newboard[i].append('|')
        return newboard

    def __str__(self):
        animals_str = '\n'.join(str(animal) for animal in self.animals)
        return f'The aquarium, sized {self.aqua_height}/{self.aqua_width} and currently in step {self.step}, contains the following animals:\n{animals_str}'

    def __repr__(self):
        board_repr = ''
        for i in self.board:
            for j in i:
                board_repr += str(j)+' '
            board_repr += '\n'
        return board_repr

    def feed_all(self):
        for animal in self.animals:
            animal.add_food(10)

    def __insert_animal_to_board(self, animal):
        x, y = animal.get_position()
        width, height = animal.get_size()
        for i in range(height):
            for j in range(width):
                if self.board[y + i][x + j] == ' ':
                    self.board[y + i][x + j] = animal.get_animal()[i][j]

    def __delete_animal_from_board(self, animal):
        if animal not in self.animals:
            raise InvalidInputException
        else:
            x, y = animal.get_position()
            for i in range(len(animal.get_animal())):
                for j in range(len(animal.get_animal()[0])):
                    self.board[y + i][x + j] = ' '


    def add_animal(self, name, age, x, y, directionH, directionV, animaltype) :

        def move_x_inside(x,wid):
            if x < 0:
                x = 1
            elif x > len(self.board[0]) - wid:
                x = len(self.board[0]) - (wid + 1)
            return x

        def move_y_inside(y, high):
            if y < 3:
                y = 3
            elif y > len(self.board) - (high + 5):
                y = len(self.board) - (high + 5)
            return y

        if animaltype == 'ocypode':
            x = move_x_inside(x,7)
            y = len(self.board) - (5)
            animal = Ocypode(name, age, x, y, directionH)
        elif animaltype == 'shrimp':
            y = len(self.board) - (4)
            x = move_x_inside(x, 7)
            animal = Shrimp(name, age, x, y, directionH)
        elif animaltype == 'molly':
            x = move_x_inside(x, 8)
            y = move_y_inside(y, 3)
            animal = Molly(name, age, x, y, directionH, directionV)
        elif animaltype == 'scalar':
            x = move_x_inside(x, 8)
            y = move_y_inside(y, 5)
            animal = Scalar(name, age, x, y, directionH, directionV)

        else:
            raise InvalidAnimalType(animaltype)



        def add_animal_fix_cord(animal):
            x, y = animal.get_position()
            animal_width, animal_height = animal.get_size()

            for an in self.animals:
                an_x, an_y = an.get_position()
                an_width, an_height = an.get_size()

                if (x < an_x + an_width and x + animal_width > an_x and
                        y < an_y + an_height and y + animal_height > an_y):
                    raise NotAvailablePlace




        animal.set_position(x, y)
        add_animal_fix_cord(animal)
        self.animals.append(animal)
        self.__insert_animal_to_board(animal)

    def __kill_animal(self, animal):
        if animal in self.animals:
            if animal.starvation() or animal.die():
                self.__delete_animal_from_board(animal)
                self.animals.remove(animal)

    def next_step(self):
        self.step += 1

        animals_copy = copy.copy(self.animals)

        for animal in animals_copy:
            self.__kill_animal(animal)

        for animal in animals_copy:
            x, y = animal.get_position()
            width = animal.get_size()[0]
            height = animal.get_size()[1]

            if animal.directionH == 0 and x == 1:
                animal.set_directionH(1)
            elif animal.directionH == 1 and x == self.aqua_width - (width + 1):
                animal.set_directionH(0)
            if animal.get_type() == 'fish':
                if animal.directionV == 0 and y == self.aqua_height - (height + 5):
                    animal.set_directionV(1)
                elif animal.directionV == 1 and y == 3:
                    animal.set_directionV(0)
            else:
                for other_animal in animals_copy:
                    if other_animal != animal and other_animal.get_type() == 'crab':
                        other_x, _ = other_animal.get_position()
                        if animal.directionH == 0 and other_animal.directionH == 1:
                            if x - 1 == other_x + 7:
                                animal.set_directionH(1)
                                other_animal.set_directionH(0)
                        elif animal.directionH == 1 and other_animal.directionH == 0:
                            if x + 7 == other_x:
                                animal.set_directionH(0)
                                other_animal.set_directionH(1)

        self.board = self.generate_board(self.aqua_width, self.aqua_height)

        if self.step % 10 == 0:
            for animal in animals_copy:
                animal.dec_food()
                animal.inc_age()

        for animal in animals_copy:
            animal.move()
            self.__insert_animal_to_board(animal)

    def several_steps(self, steps):
        for i in range(steps):
            self.next_step()


