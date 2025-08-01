class InvalidInputException(Exception):

   pass


class NotAvailablePlace(Exception):

    pass


class TooSmallAquariumSize(Exception):

    pass


class InvalidAnimalType(Exception):

    valid_types = ['molly', 'scalar', 'ocypode', 'shrimp']

    def __init__(self, item):
        self.item = item

    def __str__(self):
        return f'Error: "{self.item}" is an invalid animal type. ' \
               f'The valid animal types are: {", ".join(self.valid_types)}.'
