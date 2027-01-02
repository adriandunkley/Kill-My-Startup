"""Check monthly contribution and capacity for the bakery practice case.

Author: Adrian Dunkley
Run from the repository root with Python 3.10 or later.
"""
import argparse
import importlib.util
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "skills/kill-my-startup/scripts/unit_economics.py"
spec = importlib.util.spec_from_file_location("book_economics", FILE)
if spec is None or spec.loader is None:
    raise ImportError(f"Cannot locate the book calculator at {FILE}")
economics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(economics)


def scenario(hours: int) -> tuple[str, int | None, int]:
    """Return monthly contribution in JMD, break-even accounts and capacity."""
    if isinstance(hours, bool) or not isinstance(hours, int) or hours < 1:
        raise ValueError("Use a positive whole number of checking hours.")
    record = {
        "currency": "JMD",
        "price": "12000",
        "variable_costs": {
            "checks": hours * 1200,
            "messages": 1100,
            "support": 1500,
        },
        "revenue_fee_rate": "0.05",
        "fixed_costs": 38000,
    }
    result = economics.calculate(record)
    return result["contribution_per_unit"], result["break_even_units"], 60 // hours


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hours", nargs="+", type=int, default=[4, 5, 6, 8])
    args = parser.parse_args()
    if min(args.hours) < 1:
        parser.error("Use positive whole numbers of checking hours.")
    print("Hours    Contribution (JMD)    Break-even    Capacity")
    for hours in args.hours:
        contribution, count, capacity = scenario(hours)
        target = str(count) if count is not None else "none"
        print(f"{hours:>5} {contribution:>21} {target:>13} {capacity:>11}")


if __name__ == "__main__":
    main()
