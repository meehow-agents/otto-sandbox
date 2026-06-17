import unittest

from calculator import add, power, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)

    def test_power_positive_exponent(self):
        self.assertEqual(power(2, 3), 8)

    def test_power_zero_exponent(self):
        self.assertEqual(power(9, 0), 1)

    def test_power_negative_base_integer_exponent(self):
        self.assertEqual(power(-2, 3), -8)
        self.assertEqual(power(-2, 4), 16)

    def test_power_negative_exponent(self):
        self.assertEqual(power(2, -2), 0.25)


if __name__ == "__main__":
    unittest.main()
