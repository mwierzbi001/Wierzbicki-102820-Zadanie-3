"""Command-line interface for the calculator."""

from __future__ import annotations

import argparse
import sys

from .core import Calculator


def parse_arguments(argv: list[str]) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Simple calculator program that evaluates arithmetic expressions."
    )
    parser.add_argument(
        "expression",
        help="Arithmetic expression to evaluate, e.g. '2 + 2 * 3'",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the calculator CLI."""
    args = parse_arguments(argv or sys.argv[1:])
    calculator = Calculator()

    try:
        result = calculator.evaluate(args.expression)
        print(result)
        return 0
    except ValueError as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
