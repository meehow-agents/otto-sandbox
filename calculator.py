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


def average(numbers):
    """Return the arithmetic mean of a list of numbers.

    Raises ValueError if the list is empty.
    """
    if not numbers:
        raise ValueError("average() requires at least one number")
    return sum(numbers) / len(numbers)
