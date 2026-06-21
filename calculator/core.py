"""Calculator implementation."""

from __future__ import annotations

from typing import Optional


class Calculator:
    """Simple calculator for numeric operations."""

    def add(self, a: float, b: float) -> float:
        """Return the sum of two numbers."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Return the difference of two numbers."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Return the product of two numbers."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of two numbers.

        Raises:
            ValueError: If the divisor is zero.
        """
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b

    def evaluate(self, expression: str) -> float:
        """Evaluate a simple arithmetic expression.

        Supported operators: +, -, *, /

        Args:
            expression: Arithmetic expression to evaluate.

        Returns:
            Computed result.

        Raises:
            ValueError: If the expression is invalid.
        """
        cleaned = expression.strip()
        if not cleaned:
            raise ValueError("Expression must not be empty.")

        try:
            # Limited eval with safe globals
            result = eval(
                cleaned,
                {"__builtins__": None},
                {},
            )
        except NameError as exc:
            raise ValueError("Only numeric expressions are supported.") from exc
        except ZeroDivisionError as exc:
            raise ValueError("Division by zero is not allowed.") from exc
        except SyntaxError as exc:
            raise ValueError("Invalid arithmetic expression.") from exc
        except Exception as exc:
            raise ValueError("Unable to evaluate expression.") from exc

        if not isinstance(result, (int, float)):
            raise ValueError("Expression must evaluate to a number.")

        return float(result)
