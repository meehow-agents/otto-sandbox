import unittest

from calculator import add, modulo, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)

    def test_modulo(self):
        self.assertEqual(modulo(10, 3), 1)

    def test_modulo_zero_dividend(self):
        self.assertEqual(modulo(0, 5), 0)

    def test_modulo_negative_operands(self):
        self.assertEqual(modulo(-10, 3), -10 % 3)
        self.assertEqual(modulo(10, -3), 10 % -3)

    def test_modulo_by_zero(self):
        with self.assertRaises(ValueError):
            modulo(10, 0)


if __name__ == "__main__":
    unittest.main()
