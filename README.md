# Quick-Calc

A lightweight command-line calculator application implemented in Python. Quick-Calc supports the four fundamental arithmetic operations — addition, subtraction, multiplication, and division — along with a clear function that resets the calculator's state. The application is designed with testability as a primary concern: the core logic lives in a clean `Calculator` class that is completely decoupled from user input, making it straightforward to write isolated unit tests and end-to-end integration tests.

---

## Features

| Operation      | Example          | Result |
|----------------|------------------|--------|
| Addition       | `5 + 3`          | `8`    |
| Subtraction    | `10 - 4`         | `6`    |
| Multiplication | `6 * 7`          | `42`   |
| Division       | `9 / 3`          | `3.0`  |
| Division by 0  | `5 / 0`          | Error  |
| Clear          | `clear`          | Resets |

---

## Project Structure

```
swe-testing-assignment/
├── calc.py                    # Core Calculator class + CLI entry point
├── tests/
│   ├── __init__.py
│   ├── test_calc.py           # Unit tests (24 tests)
│   └── test_integration.py   # Integration tests (10 tests)
├── README.md
├── TESTING.md
└── .gitignore
```

---

## Setup Instructions

### Prerequisites

- Python 3.9 or higher
- pip

### Install dependencies

```bash
pip install pytest
```

No other external dependencies are required.

### Run the application

```bash
python calc.py
```

Example session:

```
=== Quick-Calc ===
Enter calculations in the form:  <number> <op> <number>
Operators: + - * /   |   Type 'clear' to reset   |   Type 'exit' to quit

>> 5 + 3
Result: 8
>> 10 / 0
Error: Division by zero is not allowed.
>> clear
Cleared. Result = 0
>> exit
Goodbye!
```

---

## How to Run Tests

Run the entire test suite with a single command:

```bash
pytest
```

Run only unit tests:

```bash
pytest tests/test_calc.py -v
```

Run only integration tests:

```bash
pytest tests/test_integration.py -v
```

Run all tests with a detailed report:

```bash
pytest -v
```

Expected output (all 34 tests should pass):

```
34 passed in 0.xx s
```

---

## Testing Framework Research: Pytest vs Unittest

### Overview

Python ships with a built-in testing module called `unittest`, which follows the `xUnit` family of frameworks and requires tests to be organised as classes that inherit from `unittest.TestCase`. Every assertion must use a specialised method such as `self.assertEqual()` or `self.assertRaises()`. This approach is explicit and portable — no additional installation is needed — but the verbosity can make test files feel bureaucratic for smaller projects. Setting up fixtures requires learning `setUp()` and `tearDown()` lifecycle hooks, which adds cognitive overhead when a test only needs a simple object instantiation.

### Why Pytest Was Chosen

Pytest is the de-facto standard for Python testing in 2024 and offers several significant advantages over `unittest`. First, assertions are written using plain Python `assert` statements, which means there is nothing new to memorise — `assert calc.add(2, 3) == 5` is immediately readable to anyone who knows Python. Second, Pytest provides dramatically better failure messages: when an assertion fails, it introspects the values on both sides of the expression and prints a clear diff, whereas `unittest` simply states which method was called. Third, Pytest's fixture system (using the `@pytest.fixture` decorator) is far more composable and readable than `setUp`/`tearDown`. Finally, Pytest automatically discovers test files named `test_*.py` without requiring any configuration, which keeps the project setup minimal.

The only disadvantage of Pytest is that it must be installed separately (`pip install pytest`), while `unittest` is part of the standard library. For a project of any meaningful size — including this assignment — the clarity and productivity gains of Pytest far outweigh that minor inconvenience. Both frameworks are compatible, meaning Pytest can also run `unittest`-style tests, giving a migration path if needed.

---

## Version

`v1.0.0` — Initial release. See [TESTING.md](TESTING.md) for the full testing strategy.
