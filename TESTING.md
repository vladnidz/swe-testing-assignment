# Testing Strategy — Quick-Calc

This document describes the testing approach used for Quick-Calc, explains the rationale behind decisions about what to test and what to omit, and explicitly maps the strategy to the concepts covered in Lecture 3 of the Advanced Software Engineering course.

---

## 1. Testing Strategy

### What Was Tested

The testing effort is focused entirely on the **functional correctness** of the `Calculator` class, which is the core of the application. The following areas are covered:

- All four arithmetic operations (`add`, `subtract`, `multiply`, `divide`) with typical inputs.
- The `clear()` method, verifying it resets both `result` and `current_input` to zero.
- The `calculate()` dispatcher, which routes operator strings to the correct method.
- **Edge cases**: division by zero, negative operands, decimal (floating-point) numbers, very large integers, and multiplying/dividing zero.
- **Error propagation**: ensuring that `ValueError` is raised with a meaningful message for invalid operations (division by zero, unknown operator).
- **End-to-end flows**: simulating realistic multi-step user interactions, including performing a calculation and then clearing, or performing two sequential calculations.

### What Was Not Tested (and Why)

| Omitted Area | Reason |
|---|---|
| Performance / speed | Quick-Calc is a single-user CLI tool with instantaneous arithmetic. Load testing or benchmarking would add no meaningful quality signal. |
| Security | The application has no network layer, no database, and no persistent storage. There is no attack surface to test. |
| CLI input parsing | The `main()` function is a thin wrapper over `calculate()`. Testing it would require mocking `input()` and capturing `stdout`, adding complexity without covering new logic paths. |
| Concurrency | The calculator is single-threaded by design; concurrency issues are not applicable. |

This reflects the principle that testing effort should be proportional to risk and complexity. Spending time on non-functional attributes that do not apply to this architecture would produce noise rather than insight.

---

## 2. Lecture 3 Concepts Applied

### 2.1 The Testing Pyramid

The Testing Pyramid recommends having a large base of fast, isolated unit tests, a smaller layer of integration tests, and the fewest end-to-end or UI tests at the top. This project's test suite reflects that structure:

```
         /\
        /  \       <- End-to-end / acceptance (not applicable for CLI)
       /----\
      /  10  \     <- Integration tests (test_integration.py)
     /--------\
    /    24    \   <- Unit tests (test_calc.py)
   /____________\
```

**24 unit tests** sit at the base. They are fast (the entire suite runs in under 0.1 s), isolated (each test creates a fresh `Calculator` instance), and highly targeted. They test a single function per test and do not depend on any other part of the system.

**10 integration tests** sit above. They invoke `calculate()` — the dispatcher — which internally calls the individual arithmetic methods. This tests the collaboration between the input layer and the computation layer, confirming that the routing logic connects correctly to the underlying functions.

There are no GUI or manual acceptance tests because Quick-Calc has no graphical interface, which is consistent with the pyramid: the narrower the top, the better.

### 2.2 Black-Box vs. White-Box Testing

**Unit tests** in `test_calc.py` use a **white-box** approach. The test author has full knowledge of the internal structure of `Calculator`: they know that `divide()` calls `raise ValueError` when `b == 0`, and they explicitly test for that. Tests like `test_divide_by_zero_raises_value_error` and `test_calculate_unknown_operator_raises` are only meaningful because the tester can see inside the implementation.

**Integration tests** in `test_integration.py` use a **black-box** approach. Each test treats `calc.calculate(a, op, b)` as a black box — it provides inputs and asserts on outputs without caring which internal method was invoked. `test_clear_after_calculation_resets_state` simulates a user pressing the equals button and then clear, checking only the visible state (`result == 0`), not the internal call sequence. This mirrors how Lecture 3 describes black-box testing: verify that the system under test produces correct outputs for given inputs, regardless of implementation details.

### 2.3 Functional vs. Non-Functional Testing

**Functional testing** answers the question: *does the software do what it is supposed to do?* Every test in this suite is functional: does `add(5, 3)` return `8`? Does `divide(5, 0)` raise the right error? Does `clear()` reset the state?

**Non-functional testing** addresses attributes like performance, security, scalability, and availability (as shown in Lecture 3's non-functional testing attributes slide). This project deliberately omits non-functional tests because:

- **Performance**: arithmetic on primitive numbers is deterministically fast; no threshold could ever be breached.
- **Security**: no user data is stored, no network calls are made.
- **Scalability**: the application serves exactly one user at a time by design.

This boundary is important to understand: non-functional requirements *do* exist implicitly (the calculator should not hang indefinitely), but they are satisfied by the Python runtime itself, not by the application logic.

### 2.4 Regression Testing

As described in Lecture 3, regression testing confirms that changes do not break existing functionality. The full test suite in this repository is designed to serve as a regression safety net for future development. The workflow would be:

1. A developer adds a new feature (e.g., a modulo operator or a square-root function).
2. Before merging, they run `pytest` to verify all 34 existing tests still pass.
3. If a test fails, it means the change introduced a regression — a previously working behaviour has been broken.

Tests chosen to maximise regression-catching value follow Lecture 3's guidance: they include frequently-used functionality (`add`, `subtract`), features most likely to break during refactoring (`calculate()` dispatcher), and edge cases that have historically caused bugs in similar software (division by zero, negative numbers, float precision).

To integrate this formally, the project could add a CI pipeline (e.g., GitHub Actions) that runs `pytest` on every pull request, turning the regression suite into an automated gate.

---

## 3. Test Results Summary

All tests were executed with:

```bash
pytest -v
```

### Unit Tests (`tests/test_calc.py`) — 24 tests

| Test Name | Type | Status |
|---|---|---|
| `TestAddition::test_add_two_positive_integers` | Unit | PASS |
| `TestAddition::test_add_positive_and_negative` | Unit | PASS |
| `TestAddition::test_add_two_floats` | Unit | PASS |
| `TestSubtraction::test_subtract_two_positive_integers` | Unit | PASS |
| `TestSubtraction::test_subtract_resulting_in_negative` | Unit | PASS |
| `TestMultiplication::test_multiply_two_integers` | Unit | PASS |
| `TestMultiplication::test_multiply_by_zero` | Unit | PASS |
| `TestMultiplication::test_multiply_two_floats` | Unit | PASS |
| `TestDivision::test_divide_two_integers` | Unit | PASS |
| `TestDivision::test_divide_resulting_in_float` | Unit | PASS |
| `TestDivision::test_divide_by_zero_raises_value_error` | Unit | PASS |
| `TestDivision::test_divide_negative_numbers` | Unit | PASS |
| `TestEdgeCases::test_add_very_large_numbers` | Unit | PASS |
| `TestEdgeCases::test_multiply_negative_by_negative` | Unit | PASS |
| `TestEdgeCases::test_divide_zero_by_number` | Unit | PASS |
| `TestEdgeCases::test_subtract_decimal_numbers` | Unit | PASS |
| `TestClear::test_clear_resets_result_to_zero` | Unit | PASS |
| `TestClear::test_clear_resets_current_input_to_zero` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_addition` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_subtraction` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_multiplication` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_division` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_unknown_operator_raises` | Unit | PASS |
| `TestCalculateDispatcher::test_calculate_stores_result_on_instance` | Unit | PASS |

### Integration Tests (`tests/test_integration.py`) — 10 tests

| Test Name | Type | Status |
|---|---|---|
| `TestFullCalculationFlow::test_addition_full_flow` | Integration | PASS |
| `TestFullCalculationFlow::test_subtraction_full_flow` | Integration | PASS |
| `TestFullCalculationFlow::test_multiplication_full_flow` | Integration | PASS |
| `TestFullCalculationFlow::test_division_full_flow` | Integration | PASS |
| `TestFullCalculationFlow::test_clear_after_calculation_resets_state` | Integration | PASS |
| `TestFullCalculationFlow::test_sequential_calculations_use_fresh_inputs` | Integration | PASS |
| `TestFullCalculationFlow::test_division_by_zero_propagates_error_to_user` | Integration | PASS |
| `TestFullCalculationFlow::test_clear_after_division_by_zero_restores_clean_state` | Integration | PASS |
| `TestFullCalculationFlow::test_float_input_and_output_flow` | Integration | PASS |
| `TestFullCalculationFlow::test_negative_result_flow` | Integration | PASS |

**Total: 34 / 34 tests passed.**
