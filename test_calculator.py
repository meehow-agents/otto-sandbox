import unittest

from calculator import Calculator, add, subtract


class TestCalculatorFunctions(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 4), -4)


class TestCalculatorClass(unittest.TestCase):
    def test_memory_starts_at_zero(self):
        calculator = Calculator()

        self.assertEqual(calculator.recall(), 0)

    def test_store_recall_and_clear_memory(self):
        calculator = Calculator()

        calculator.store(12.5)
        self.assertEqual(calculator.recall(), 12.5)

        calculator.clear()
        self.assertEqual(calculator.recall(), 0)

    def test_store_rejects_non_numeric_values(self):
        calculator = Calculator()

        with self.assertRaises(TypeError):
            calculator.store("not a number")

        self.assertEqual(calculator.recall(), 0)

    def test_store_rejects_boolean_values(self):
        calculator = Calculator()

        with self.assertRaises(TypeError):
            calculator.store(True)

        self.assertEqual(calculator.recall(), 0)

    def test_add_and_subtract_methods_return_results(self):
        calculator = Calculator()

        self.assertEqual(calculator.add(2, 3), 5)
        self.assertEqual(calculator.subtract(10, 4), 6)

    def test_operation_history_records_calculations_and_memory_operations(self):
        calculator = Calculator()

        calculator.add(2, 3)
        calculator.subtract(10, 4)
        calculator.store(9)
        calculator.recall()
        calculator.clear()

        self.assertEqual(
            calculator.history,
            [
                {"operation": "add", "operands": (2, 3), "result": 5},
                {"operation": "subtract", "operands": (10, 4), "result": 6},
                {"operation": "store", "value": 9},
                {"operation": "recall", "result": 9},
                {"operation": "clear", "previous_value": 9, "result": 0},
            ],
        )

    def test_history_returns_an_independent_copy(self):
        calculator = Calculator()
        calculator.add(1, 2)

        history = calculator.history
        history.append({"operation": "tamper"})
        history[0]["result"] = 99

        self.assertEqual(
            calculator.history,
            [{"operation": "add", "operands": (1, 2), "result": 3}],
        )

    def test_invalid_calculation_operands_raise_and_do_not_record_history(self):
        calculator = Calculator()

        with self.assertRaises(TypeError):
            calculator.add("1", 2)
        with self.assertRaises(TypeError):
            calculator.subtract(4, False)

        self.assertEqual(calculator.history, [])

    def test_clear_history_removes_operation_history(self):
        calculator = Calculator()
        calculator.store(5)
        calculator.add(1, 1)

        calculator.clear_history()

        self.assertEqual(calculator.history, [])
        self.assertEqual(calculator.recall(), 5)


if __name__ == "__main__":
    unittest.main()
