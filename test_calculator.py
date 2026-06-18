import unittest

from calculator import Stats, add, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)


class TestStatsMean(unittest.TestCase):
    def test_mean_basic(self):
        self.assertEqual(Stats.mean([1, 2, 3, 4]), 2.5)
        self.assertEqual(Stats.mean([10, 20, 30]), 20)

    def test_mean_single_value(self):
        self.assertEqual(Stats.mean([7]), 7)

    def test_mean_negative_numbers(self):
        self.assertEqual(Stats.mean([-1, 1]), 0)
        self.assertEqual(Stats.mean([-2, -4]), -3)

    def test_mean_empty_raises(self):
        with self.assertRaises(ValueError):
            Stats.mean([])


class TestStatsMedian(unittest.TestCase):
    def test_median_odd_count(self):
        self.assertEqual(Stats.median([1, 2, 3]), 2)

    def test_median_even_count(self):
        self.assertEqual(Stats.median([1, 2, 3, 4]), 2.5)

    def test_median_unsorted_input(self):
        self.assertEqual(Stats.median([5, 1, 3]), 3)
        self.assertEqual(Stats.median([4, 1, 3, 2]), 2.5)

    def test_median_single_value(self):
        self.assertEqual(Stats.median([42]), 42)

    def test_median_empty_raises(self):
        with self.assertRaises(ValueError):
            Stats.median([])


class TestStatsMode(unittest.TestCase):
    def test_mode_single(self):
        self.assertEqual(Stats.mode([1, 2, 2, 3]), [2])

    def test_mode_repeated_multimodal(self):
        self.assertEqual(Stats.mode([1, 1, 2, 2, 3]), [1, 2])

    def test_mode_all_unique_returns_all_sorted(self):
        self.assertEqual(Stats.mode([3, 1, 2]), [1, 2, 3])

    def test_mode_single_value(self):
        self.assertEqual(Stats.mode([9]), [9])

    def test_mode_empty_raises(self):
        with self.assertRaises(ValueError):
            Stats.mode([])


if __name__ == "__main__":
    unittest.main()
