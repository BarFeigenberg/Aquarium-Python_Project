from unittest import TestCase
from Molly import Molly

class TestMolly(TestCase):
    def setUp(self):
        self.molly = Molly('mymolly', 12, 10, 10, 0, 0)

    def test_init(self):
        self.assertEqual('mymolly', self.molly.name)
        self.assertEqual(12, self.molly.age)
        self.assertEqual((10, 10), self.molly.get_position())
        self.assertEqual(0, self.molly.get_directionH())
        self.assertEqual(0, self.molly.get_directionV())

    def test_type(self):
        self.assertEqual('fish', self.molly.get_type())

    def test_get_size(self):
        self.assertEqual((8, 3), self.molly.get_size())

    def test_str(self):
        self.assertEqual(str(self.molly), "The molly mymolly is 12 years old and has 10 food.")

    def test_get_position(self):
        self.assertEqual(self.molly.get_position(), (10, 10))

    def test_set_position(self):
        self.molly.set_position(20, 20)
        self.assertEqual(self.molly.get_position(), (20, 20))

    def test_dec_food(self):
        self.molly.dec_food()
        self.assertEqual(self.molly.food, 9)

    def test_add_food(self):
        self.molly.add_food(5)
        self.assertEqual(self.molly.food, 15)

    def test_inc_age(self):
        self.molly.inc_age()
        self.assertEqual(self.molly.age, 13)

    def test_move(self):
        self.molly.move()
        self.assertEqual(self.molly.get_position(), (9, 11))

    def test_get_directionH(self):
        self.assertEqual(self.molly.get_directionH(), 0)

    def test_set_directionH(self):
        self.molly.set_directionH(1)
        self.assertEqual(self.molly.get_directionH(), 1)

    def test_starvation(self):
        self.molly.food = 0
        self.assertTrue(self.molly.starvation())

    def test_die(self):
        self.molly.age = 120
        self.assertTrue(self.molly.die())

    def test_repr(self):
        self.molly.set_directionH(0)
        molly_repr_left = repr(self.molly)
        expected_repr_left = " ***** *\n********\n ***** *"
        self.assertEqual(molly_repr_left, expected_repr_left)

        self.molly.set_directionH(1)
        molly_repr_right = repr(self.molly)
        expected_repr_right = "*  ***** \n********\n*  ***** "
        self.assertEqual(molly_repr_right, expected_repr_right)

    def test_get_animal(self):
        molly_left = [[" ", "*", "*", "*", "*", " ", " ", "*"],
                      ["*", "*", "*", "*", "*", "*", "*", "*"],
                      [" ", "*", "*", "*", "*", " ", " ", "*"]]

        molly_right = [["*", " ", " ", "*", "*", "*", "*", " "],
                       ["*", "*", "*", "*", "*", "*", "*", "*"],
                       ["*", " ", " ", "*", "*", "*", "*", " "]]

        self.assertEqual(molly_left, self.molly.get_animal(), msg='Error in get_animal for directionH = 0')

        self.molly.set_directionH(1)

        self.assertEqual(molly_right, self.molly.get_animal(), msg='Error in get_animal for directionH = 1')
