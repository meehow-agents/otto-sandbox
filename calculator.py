"""Tiny calculator module for the Otto sandbox.

Deliberately small and dependency-free, so coding tasks have real code to modify
and a real test suite to verify against. Nothing here is production code.
"""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


class Stats:
    """Simple summary statistics over a sequence of numbers.

    Methods are static, so they can be called without instantiating the class
    (for example, ``Stats.mean([1, 2, 3])``). Every method raises ``ValueError``
    when given an empty sequence.
    """

    @staticmethod
    def mean(numbers):
        """Return the arithmetic mean of numbers.

        Raises ValueError if numbers is empty.
        """
        if not numbers:
            raise ValueError("mean() requires at least one number")
        return sum(numbers) / len(numbers)

    @staticmethod
    def median(numbers):
        """Return the median of numbers.

        For an odd count, returns the middle value; for an even count, returns
        the average of the two middle values. Raises ValueError if numbers is
        empty.
        """
        if not numbers:
            raise ValueError("median() requires at least one number")
        ordered = sorted(numbers)
        n = len(ordered)
        mid = n // 2
        if n % 2 == 1:
            return ordered[mid]
        return (ordered[mid - 1] + ordered[mid]) / 2

    @staticmethod
    def mode(numbers):
        """Return the mode(s) of numbers as a sorted list.

        Every value tied for the highest frequency is included, so the result
        is ``[x]`` when there is a single mode and a longer list when several
        values are equally common. Raises ValueError if numbers is empty.
        """
        if not numbers:
            raise ValueError("mode() requires at least one number")
        counts = {}
        for value in numbers:
            counts[value] = counts.get(value, 0) + 1
        highest = max(counts.values())
        return sorted(value for value, count in counts.items() if count == highest)
