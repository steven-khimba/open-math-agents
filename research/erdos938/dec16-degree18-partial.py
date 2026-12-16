#!/usr/bin/env python3
"""Check the completed portions of the degree-18 residual scan."""

import importlib.util
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    "degree16_checks", HERE / "dec16-degree16.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)
checks.N = 18


def main():
    pairs, counts, unresolved = [], {}, None
    path = HERE / "dec16-degree18-partial.log"
    for line in path.read_text().splitlines():
        fields = line.split()
        if fields[0] == "pair":
            _, n, d, f, odd = fields
            assert n == "18"
            pairs.append((int(d), checks.parse_poly(f), checks.parse_poly(odd)))
        elif fields[0] == "count":
            _, n, d, value = fields
            assert n == "18"
            counts[int(d)] = int(value)
        else:
            assert fields[:3] == ["partial_total", "18", "11"]
            assert fields[3] == "unresolved"
            unresolved = tuple(map(int, fields[4:]))
    assert counts == {4: 4, 6: 2, 8: 2, 10: 0,
                      18: 2, 20: 0, 22: 0, 24: 1}
    assert len(pairs) == 11 and unresolved == (12, 14, 16)

    reflection = imprimitive = 0
    for index, (odd_degree, f, d) in enumerate(pairs, 1):
        assert checks.gcd_degree(f, d) == 0
        columns, rank, augmented = checks.lift_ranks(f, d)
        assert rank == augmented == columns
        period = checks.support_period(f, d)
        exponent_gcd = gcd(36, period)
        if exponent_gcd > 1:
            kind = f"nonminimal(gcd>={exponent_gcd})"
            imprimitive += 1
        else:
            assert f == f[::-1] and d == d[::-1]
            kind = "reflection-even"
            reflection += 1
        print(f"pair={index} d={odd_degree} rank={rank}/{columns} "
              f"period={period} class={kind}")
    assert (reflection, imprimitive) == (4, 7)
    print("classification: 4 even-degree reflections, 7 imprimitive pairs")
    print("excluded odd-part degrees: 4,6,8,10,18,20,22,24")
    print("unresolved odd-part degrees: 12,14,16")


if __name__ == "__main__":
    main()
