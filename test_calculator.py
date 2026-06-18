import unittest

from calculator import add, percentage, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)

    def test_percentage(self):
        self.assertEqual(percentage(25, 200), 12.5)
        self.assertEqual(percentage(50, 50), 100)
        self.assertEqual(percentage(0, 10), 0)

    def test_percentage_zero_total(self):
        with self.assertRaises(ValueError):
            percentage(5, 0)


if __name__ == "__main__":
    unittest.main()
