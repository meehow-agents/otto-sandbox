import unittest

from calculator import add, subtract, divide


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)

    def test_divide(self):
        self.assertEqual(divide(6, 3), 2)
        self.assertEqual(divide(5, 2), 2.5)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_divide_edge_cases(self):
        self.assertEqual(divide(-6, 3), -2)
        self.assertEqual(divide(6, -3), -2)
        self.assertEqual(divide(-6, -3), 2)
        self.assertEqual(divide(0, 5), 0)


if __name__ == "__main__":
    unittest.main()
