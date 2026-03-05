"""
Unit tests for the Calculator class in calc.py.

Each test is isolated and verifies a single function or behaviour.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calc import Calculator


class TestAddition:
    """Tests for the add() method."""

    def test_add_two_positive_integers(self):
        calc = Calculator()
        assert calc.add(5, 3) == 8

    def test_add_positive_and_negative(self):
        calc = Calculator()
        assert calc.add(10, -4) == 6

    def test_add_two_floats(self):
        calc = Calculator()
        result = calc.add(1.5, 2.5)
        assert result == pytest.approx(4.0)


class TestSubtraction:
    """Tests for the subtract() method."""

    def test_subtract_two_positive_integers(self):
        calc = Calculator()
        assert calc.subtract(10, 4) == 6

    def test_subtract_resulting_in_negative(self):
        calc = Calculator()
        assert calc.subtract(3, 7) == -4


class TestMultiplication:
    """Tests for the multiply() method."""

    def test_multiply_two_integers(self):
        calc = Calculator()
        assert calc.multiply(6, 7) == 42

    def test_multiply_by_zero(self):
        calc = Calculator()
        assert calc.multiply(99, 0) == 0

    def test_multiply_two_floats(self):
        calc = Calculator()
        result = calc.multiply(2.5, 4.0)
        assert result == pytest.approx(10.0)


class TestDivision:
    """Tests for the divide() method."""

    def test_divide_two_integers(self):
        calc = Calculator()
        assert calc.divide(10, 2) == 5.0

    def test_divide_resulting_in_float(self):
        calc = Calculator()
        result = calc.divide(7, 2)
        assert result == pytest.approx(3.5)

    def test_divide_by_zero_raises_value_error(self):
        calc = Calculator()
        with pytest.raises(ValueError, match="Division by zero is not allowed."):
            calc.divide(5, 0)

    def test_divide_negative_numbers(self):
        calc = Calculator()
        result = calc.divide(-8, 2)
        assert result == -4.0


class TestEdgeCases:
    """Edge case and boundary tests."""

    def test_add_very_large_numbers(self):
        calc = Calculator()
        result = calc.add(1_000_000_000, 999_999_999)
        assert result == 1_999_999_999

    def test_multiply_negative_by_negative(self):
        calc = Calculator()
        assert calc.multiply(-3, -4) == 12

    def test_divide_zero_by_number(self):
        calc = Calculator()
        assert calc.divide(0, 5) == 0.0

    def test_subtract_decimal_numbers(self):
        calc = Calculator()
        result = calc.subtract(5.5, 2.2)
        assert result == pytest.approx(3.3)


class TestClear:
    """Tests for the clear() method."""

    def test_clear_resets_result_to_zero(self):
        calc = Calculator()
        calc.result = 42
        calc.clear()
        assert calc.result == 0

    def test_clear_resets_current_input_to_zero(self):
        calc = Calculator()
        calc.current_input = 99
        calc.clear()
        assert calc.current_input == 0


class TestCalculateDispatcher:
    """Tests for the calculate() dispatcher method."""

    def test_calculate_addition(self):
        calc = Calculator()
        assert calc.calculate(3, "+", 4) == 7

    def test_calculate_subtraction(self):
        calc = Calculator()
        assert calc.calculate(10, "-", 3) == 7

    def test_calculate_multiplication(self):
        calc = Calculator()
        assert calc.calculate(4, "*", 5) == 20

    def test_calculate_division(self):
        calc = Calculator()
        assert calc.calculate(9, "/", 3) == 3.0

    def test_calculate_unknown_operator_raises(self):
        calc = Calculator()
        with pytest.raises(ValueError, match="Unknown operator"):
            calc.calculate(1, "^", 2)

    def test_calculate_stores_result_on_instance(self):
        calc = Calculator()
        calc.calculate(6, "*", 7)
        assert calc.result == 42
