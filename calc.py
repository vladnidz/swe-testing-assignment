"""
Quick-Calc: A simple command-line calculator application.

Supports addition, subtraction, multiplication, division, and clear.
"""


class Calculator:
    """Stateful calculator that tracks a running result and current input."""

    def __init__(self):
        self.result = 0
        self.current_input = 0

    def add(self, a: float, b: float) -> float:
        """Return the sum of a and b."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Return the difference of a and b."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Return the product of a and b."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of a divided by b.

        Raises:
            ValueError: If b is zero.
        """
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b

    def clear(self) -> None:
        """Reset the current input and result to zero."""
        self.result = 0
        self.current_input = 0

    def calculate(self, a: float, operator: str, b: float) -> float:
        """Perform a calculation given two operands and an operator string.

        Args:
            a: Left operand.
            operator: One of '+', '-', '*', '/'.
            b: Right operand.

        Returns:
            The computed result stored in self.result.

        Raises:
            ValueError: For division by zero or unknown operator.
        """
        if operator == "+":
            self.result = self.add(a, b)
        elif operator == "-":
            self.result = self.subtract(a, b)
        elif operator == "*":
            self.result = self.multiply(a, b)
        elif operator == "/":
            self.result = self.divide(a, b)
        else:
            raise ValueError(f"Unknown operator: '{operator}'")
        return self.result


def main():
    """Interactive command-line interface for Quick-Calc."""
    calc = Calculator()
    print("=== Quick-Calc ===")
    print("Enter calculations in the form:  <number> <op> <number>")
    print("Operators: + - * /   |   Type 'clear' to reset   |   Type 'exit' to quit\n")

    while True:
        user_input = input(">> ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "clear":
            calc.clear()
            print("Cleared. Result = 0")
            continue

        parts = user_input.split()
        if len(parts) != 3:
            print("Invalid input. Use format: <number> <operator> <number>")
            continue

        try:
            a = float(parts[0])
            operator = parts[1]
            b = float(parts[2])
            result = calc.calculate(a, operator, b)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
