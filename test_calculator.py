import unittest

from calculator import add, average, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)
        self.assertEqual(average([10]), 10)
        self.assertAlmostEqual(average([1, 2]), 1.5)
        self.assertAlmostEqual(average([-3, 3]), 0)

    def test_average_empty_raises(self):
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()
