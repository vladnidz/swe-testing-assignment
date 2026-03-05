"""
Integration tests for Quick-Calc.

These tests verify that the input-parsing layer (the calculate() dispatcher)
and the underlying arithmetic operations work correctly together as a system.
Rather than testing individual functions in isolation, each test simulates a
realistic user interaction: provide an expression, receive a result.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calc import Calculator


class TestFullCalculationFlow:
    """
    Simulate end-to-end user interactions through the calculate() dispatcher.
    This is analogous to a user entering values and pressing '=' on the UI.
    """

    def test_addition_full_flow(self):
        """User enters '5 + 3' and expects result '8'."""
        calc = Calculator()
        result = calc.calculate(5, "+", 3)
        assert result == 8
        assert calc.result == 8

    def test_subtraction_full_flow(self):
        """User enters '10 - 4' and expects result '6'."""
        calc = Calculator()
        result = calc.calculate(10, "-", 4)
        assert result == 6
        assert calc.result == 6

    def test_multiplication_full_flow(self):
        """User enters '6 * 7' and expects result '42'."""
        calc = Calculator()
        result = calc.calculate(6, "*", 7)
        assert result == 42
        assert calc.result == 42

    def test_division_full_flow(self):
        """User enters '9 / 3' and expects result '3.0'."""
        calc = Calculator()
        result = calc.calculate(9, "/", 3)
        assert result == 3.0
        assert calc.result == 3.0

    def test_clear_after_calculation_resets_state(self):
        """
        Simulate: user performs a calculation, then presses 'Clear'.
        The display (calc.result) must reset to 0.
        """
        calc = Calculator()
        calc.calculate(5, "+", 3)
        assert calc.result == 8  # confirm the calculation was stored

        calc.clear()

        assert calc.result == 0
        assert calc.current_input == 0

    def test_sequential_calculations_use_fresh_inputs(self):
        """
        Simulate two back-to-back calculations to confirm the calculator
        handles independent operations correctly without carrying over state.
        """
        calc = Calculator()

        # First interaction
        calc.calculate(10, "*", 5)
        assert calc.result == 50

        # Second independent interaction (no dependency on previous result)
        calc.calculate(20, "-", 8)
        assert calc.result == 12

    def test_division_by_zero_propagates_error_to_user(self):
        """
        Simulate a user attempting to divide by zero.
        The system must raise a ValueError with an understandable message.
        """
        calc = Calculator()
        with pytest.raises(ValueError, match="Division by zero is not allowed."):
            calc.calculate(7, "/", 0)

    def test_clear_after_division_by_zero_restores_clean_state(self):
        """
        After a failed operation, clear() should still restore a known-good state.
        """
        calc = Calculator()
        calc.result = 100

        with pytest.raises(ValueError):
            calc.calculate(5, "/", 0)

        # result was not overwritten because divide() raised before assignment
        calc.clear()
        assert calc.result == 0
        assert calc.current_input == 0

    def test_float_input_and_output_flow(self):
        """User enters '1.5 + 2.5' and expects result '4.0'."""
        calc = Calculator()
        result = calc.calculate(1.5, "+", 2.5)
        assert result == pytest.approx(4.0)

    def test_negative_result_flow(self):
        """User enters '3 - 10' and expects result '-7'."""
        calc = Calculator()
        result = calc.calculate(3, "-", 10)
        assert result == -7
        assert calc.result == -7
