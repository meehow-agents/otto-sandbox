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


def percentage(value, total):
    """Return what percent value is of total.

    For example, percentage(25, 200) == 12.5. Raises ValueError if total is 0.
    """
    if total == 0:
        raise ValueError("total must not be zero")
    return value / total * 100
