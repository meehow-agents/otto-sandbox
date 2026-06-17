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


def modulo(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("modulo by zero")
    return a % b
