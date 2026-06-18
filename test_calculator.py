import unittest

from calculator import Calculator, add, subtract


class TestModuleFunctions(unittest.TestCase):
    """The original module-level helpers must keep working unchanged."""

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)


class TestCalculatorConstruction(unittest.TestCase):
    def test_default_initial_value_is_zero(self):
        self.assertEqual(Calculator().value, 0)

    def test_initial_value_is_honored(self):
        self.assertEqual(Calculator(42).value, 42)

    def test_fresh_calculator_has_empty_history(self):
        self.assertEqual(Calculator().history, [])

    def test_fresh_calculator_memory_is_zero(self):
        self.assertEqual(Calculator().recall(), 0)


class TestArithmetic(unittest.TestCase):
    def test_add_updates_value(self):
        self.assertEqual(Calculator(10).add(5).value, 15)

    def test_subtract_updates_value(self):
        self.assertEqual(Calculator(10).subtract(4).value, 6)

    def test_multiply_updates_value(self):
        self.assertEqual(Calculator(6).multiply(7).value, 42)

    def test_divide_updates_value(self):
        self.assertEqual(Calculator(20).divide(4).value, 5)

    def test_operations_compose_in_sequence(self):
        calc = Calculator()
        calc.add(10)
        calc.subtract(3)
        calc.multiply(2)
        self.assertEqual(calc.value, 14)


class TestChaining(unittest.TestCase):
    def test_each_method_returns_self(self):
        calc = Calculator()
        self.assertIs(calc.add(1), calc)
        self.assertIs(calc.subtract(1), calc)
        self.assertIs(calc.multiply(1), calc)
        self.assertIs(calc.divide(1), calc)

    def test_chained_expression(self):
        self.assertEqual(Calculator(10).add(5).multiply(2).subtract(10).value, 20)


class TestMemory(unittest.TestCase):
    def test_store_explicit_value_then_recall(self):
        calc = Calculator()
        calc.store(99)
        self.assertEqual(calc.recall(), 99)

    def test_store_without_argument_stores_running_value(self):
        calc = Calculator(7).add(3)  # value is 10
        calc.store()
        self.assertEqual(calc.recall(), 10)

    def test_store_does_not_change_running_value(self):
        calc = Calculator(5)
        calc.store(123)
        self.assertEqual(calc.value, 5)

    def test_clear_resets_memory_to_zero(self):
        calc = Calculator()
        calc.store(50)
        calc.clear()
        self.assertEqual(calc.recall(), 0)

    def test_clear_memory_is_alias_for_clear(self):
        self.assertIs(Calculator.clear_memory, Calculator.clear)

    def test_clear_memory_alias_clears_memory(self):
        calc = Calculator()
        calc.store(50)
        calc.clear_memory()
        self.assertEqual(calc.recall(), 0)


class TestHistory(unittest.TestCase):
    def test_history_records_each_operation_in_order(self):
        calc = Calculator(0).add(5).multiply(3).subtract(2)
        names = [entry.operation for entry in calc.history]
        self.assertEqual(names, ["add", "multiply", "subtract"])

    def test_history_entry_content(self):
        entry = Calculator(10).add(5).history[0]
        self.assertEqual(entry.operation, "add")
        self.assertEqual(entry.operand, 5)
        self.assertEqual(entry.result, 15)

    def test_history_tracks_running_results(self):
        results = [e.result for e in Calculator(0).add(5).multiply(3).history]
        self.assertEqual(results, [5, 15])

    def test_history_property_returns_a_copy(self):
        calc = Calculator().add(1)
        returned = calc.history
        returned.append("tampered")
        self.assertEqual(len(calc.history), 1)

    def test_history_entries_are_immutable(self):
        entry = Calculator().add(1).history[0]
        with self.assertRaises(AttributeError):
            entry.result = 999

    def test_clear_history_empties_history(self):
        calc = Calculator().add(1).multiply(2)
        calc.clear_history()
        self.assertEqual(calc.history, [])

    def test_clear_history_leaves_value_untouched(self):
        calc = Calculator(0).add(8)
        calc.clear_history()
        self.assertEqual(calc.value, 8)


class TestDivideByZero(unittest.TestCase):
    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            Calculator(10).divide(0)

    def test_divide_by_zero_leaves_value_unchanged(self):
        calc = Calculator(10)
        with self.assertRaises(ZeroDivisionError):
            calc.divide(0)
        self.assertEqual(calc.value, 10)

    def test_divide_by_zero_leaves_history_unchanged(self):
        calc = Calculator(10).add(5)  # one history entry, value 15
        before = calc.history
        with self.assertRaises(ZeroDivisionError):
            calc.divide(0)
        self.assertEqual(calc.history, before)
        self.assertEqual(calc.value, 15)


if __name__ == "__main__":
    unittest.main()
