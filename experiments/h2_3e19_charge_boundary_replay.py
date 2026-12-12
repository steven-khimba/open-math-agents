"""Verify that the charge search retains a singleton prime window."""

import argparse
from fractions import Fraction
from pathlib import Path

from h2_3e19_charge_replay import could_be_prime, native_input, next_rows, run_native_input


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("native", type=Path, help="compiled GMP backend")
    args = parser.parse_args()

    p = 786431
    assert could_be_prime(p) and p + 1 == 3 * 2**18
    lower = Fraction(p + 1, p)
    upper = 1 + Fraction(2, 2 * p - 1)
    assert Fraction(1) / (upper - 1) == p - Fraction(1, 2)
    assert next_rows((), 1, p - 1, p) == [(p, frozenset(), 1, 1)]
    request = native_input(
        [((), 1, Fraction(1))], p, p, lower, 0, True, 1, [(p, 1)], upper,
    )
    assert run_native_input(args.native, request) == (2, 1, 0)
    print(f"Both searches retain {p} when it is the only admissible next prime.")


if __name__ == "__main__":
    main()
