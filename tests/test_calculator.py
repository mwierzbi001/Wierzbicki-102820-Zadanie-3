"""Unit tests for calculator package."""

from calculator import Calculator


def test_add() -> None:
    calculator = Calculator()
    assert calculator.add(1, 2) == 3


def test_subtract() -> None:
    calculator = Calculator()
    assert calculator.subtract(5, 2) == 3


def test_multiply() -> None:
    calculator = Calculator()
    assert calculator.multiply(3, 4) == 12


def test_divide() -> None:
    calculator = Calculator()
    assert calculator.divide(10, 2) == 5


def test_divide_by_zero() -> None:
    calculator = Calculator()
    try:
        calculator.divide(10, 0)
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert str(exc) == "Division by zero is not allowed."


def test_evaluate_expression() -> None:
    calculator = Calculator()
    assert calculator.evaluate("2 + 3 * 4") == 14


def test_evaluate_invalid_expression() -> None:
    calculator = Calculator()
    try:
        calculator.evaluate("2 + foo")
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "Only numeric expressions" in str(exc)


def test_evaluate_empty_expression() -> None:
    calculator = Calculator()
    try:
        calculator.evaluate("")
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert str(exc) == "Expression must not be empty."
