#!/usr/bin/env python3
"""Exact finite controls for the dominant-simple abundance identities."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[2] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

import upn  # noqa: E402


def valuation(n: int, p: int) -> int:
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def report(number: int) -> dict:
    components = upn.factorization(number)
    a = components[2]
    successors = {p: p**e + 1 for p, e in components.items()}
    rows = []
    for p, exponent in sorted(components.items()):
        if p == 2 or exponent != 1:
            continue
        abundance = Fraction(1, 1)
        for q, e in components.items():
            if q not in (2, p):
                abundance *= Fraction(q**e + 1, q**e)
        expected = Fraction(2 ** (a + 1) * p, (2**a + 1) * (p + 1))
        assert abundance == expected and abundance < 2
        gap = 2 - abundance
        row_count = len(components) - 2
        if row_count:
            assert gap >= Fraction(1, 2 * (8 * row_count) ** (2**row_count))

        repeated_suppliers = []
        for q, e in sorted(components.items()):
            if q == 2 or e < 2 or successors[q] % p:
                continue
            binary_input = valuation(successors[2], q)
            closer_return = valuation(p + 1, q)
            other_input = sum(
                valuation(successors[r], q)
                for r in components if r not in (2, p)
            )
            assert binary_input + closer_return + other_input == e
            repeated_suppliers.append({
                "base": q,
                "exponent": e,
                "binary_input": binary_input,
                "closer_return": closer_return,
                "other_input": other_input,
            })
        rows.append({
            "simple_row": p,
            "dyadic_cost": valuation(p + 1, 2),
            "odd_output": upn.odd_part(p + 1),
            "other_row_count": row_count,
            "rest_abundance": str(abundance),
            "gap_from_two": str(gap),
            "repeated_suppliers": repeated_suppliers,
        })
    return {"number": number, "a": a, "simple_rows": rows}


if __name__ == "__main__":
    print(json.dumps([report(n) for n in upn.KNOWN_UPNS], indent=2))
