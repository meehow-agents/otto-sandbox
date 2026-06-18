"""Tiny calculator module for the Otto sandbox.

Deliberately small and dependency-free, so coding tasks have real code to modify
and a real test suite to verify against. Nothing here is production code.
"""

from numbers import Real


def _validate_number(value, name):
    """Raise TypeError unless value is a real, non-boolean number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


class Calculator:
    """Calculator with memory and a history of performed operations."""

    def __init__(self):
        self._memory = 0
        self._history = []

    @property
    def history(self):
        """Return a copy of the operation history."""
        return [entry.copy() for entry in self._history]

    def store(self, value):
        """Store a numeric value in memory."""
        _validate_number(value, "value")
        self._memory = value
        self._history.append({"operation": "store", "value": value})

    def recall(self):
        """Return the current memory value."""
        self._history.append({"operation": "recall", "result": self._memory})
        return self._memory

    def clear(self):
        """Reset memory to zero."""
        previous_value = self._memory
        self._memory = 0
        self._history.append(
            {"operation": "clear", "previous_value": previous_value, "result": 0}
        )

    def clear_history(self):
        """Remove all recorded operations without changing memory."""
        self._history.clear()

    def add(self, a, b):
        """Return a plus b and record the operation."""
        _validate_number(a, "a")
        _validate_number(b, "b")
        result = add(a, b)
        self._history.append({"operation": "add", "operands": (a, b), "result": result})
        return result

    def subtract(self, a, b):
        """Return a minus b and record the operation."""
        _validate_number(a, "a")
        _validate_number(b, "b")
        result = subtract(a, b)
        self._history.append(
            {"operation": "subtract", "operands": (a, b), "result": result}
        )
        return result
