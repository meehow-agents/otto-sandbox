"""Tiny calculator module for the Otto sandbox.

Deliberately small and dependency-free, so coding tasks have real code to modify
and a real test suite to verify against. Nothing here is production code.
"""

from collections import namedtuple


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


# An immutable record of a single operation applied to a Calculator. Using a
# namedtuple means callers can read entry.operation / .operand / .result but
# cannot mutate an entry in place.
Operation = namedtuple("Operation", ["operation", "operand", "result"])


class Calculator:
    """A stateful calculator with a running value, memory, and operation history.

    The running value is exposed read-only via ``value``; arithmetic methods
    update it, append an immutable entry to the history, and return ``self`` so
    calls can be chained::

        Calculator(10).add(5).multiply(2).value  # -> 30
    """

    def __init__(self, initial=0):
        """Create a calculator, optionally seeded with an initial value."""
        self._value = initial
        self._memory = 0
        self._history = []

    @property
    def value(self):
        """The current running value (read-only)."""
        return self._value

    def _record(self, operation, operand, result):
        """Update the running value and append an immutable history entry."""
        self._value = result
        self._history.append(Operation(operation, operand, result))

    # --- Arithmetic ------------------------------------------------------

    def add(self, operand):
        """Add ``operand`` to the running value. Returns self for chaining."""
        self._record("add", operand, self._value + operand)
        return self

    def subtract(self, operand):
        """Subtract ``operand`` from the running value. Returns self."""
        self._record("subtract", operand, self._value - operand)
        return self

    def multiply(self, operand):
        """Multiply the running value by ``operand``. Returns self."""
        self._record("multiply", operand, self._value * operand)
        return self

    def divide(self, operand):
        """Divide the running value by ``operand``. Returns self.

        Dividing by zero raises ``ZeroDivisionError`` and leaves the running
        value and history completely unchanged.
        """
        if operand == 0:
            raise ZeroDivisionError("division by zero")
        self._record("divide", operand, self._value / operand)
        return self

    # --- Memory ----------------------------------------------------------

    def store(self, value=None):
        """Store a value in memory.

        With no argument, stores the current running value (classic M+
        behavior). Otherwise stores the value given.
        """
        self._memory = self._value if value is None else value
        return self

    def recall(self):
        """Return the value currently held in memory."""
        return self._memory

    def clear(self):
        """Clear memory, resetting it to 0."""
        self._memory = 0
        return self

    # Alias: clear_memory reads more explicitly at call sites that also touch
    # history. It is the same operation as clear().
    clear_memory = clear

    # --- History ---------------------------------------------------------

    @property
    def history(self):
        """A copy of the operation history.

        Returns a fresh list of immutable ``Operation`` entries, so mutating
        the returned list (or attempting to mutate an entry) never affects the
        calculator's internal state.
        """
        return list(self._history)

    def clear_history(self):
        """Discard all recorded operations."""
        self._history = []
        return self
