#!/usr/bin/env python3
"""Independent checks and lifting classification for cover degree 18."""

import importlib.util
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("degree16_checks", HERE / "dec16-degree16.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)
checks.N = 18


def main():
    pairs, counts, total = [], {}, None
    for line in (HERE / "dec16-degree18-residual.log").read_text().splitlines():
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
            assert fields[:2] == ["total", "18"]
            total = int(fields[2])
    assert counts == {4:4,6:2,8:2,10:0,12:6,14:0,16:2,18:2,20:0,22:0,24:1}
    assert total == len(pairs) == 19

    classes = {"reflection":0, "imprimitive":0, "no_lift":0}
    for index, (odd_degree, f, d) in enumerate(pairs, 1):
        assert checks.gcd_degree(f, d) == 0
        columns, rank, augmented = checks.lift_ranks(f, d)
        assert rank == columns
        period = checks.support_period(f, d)
        exponent_gcd = gcd(36, period)
        if augmented > rank:
            kind = "no-23-adic-lift"
            classes["no_lift"] += 1
        elif exponent_gcd > 1:
            kind = f"nonminimal(gcd>={exponent_gcd})"
            classes["imprimitive"] += 1
        else:
            assert f == f[::-1] and d == d[::-1]
            kind = "reflection-even"
            classes["reflection"] += 1
        print(f"pair={index} d={odd_degree} rank={rank}/{columns} "
              f"aug={augmented} period={period} class={kind}")
    assert classes == {"reflection":4, "imprimitive":11, "no_lift":4}
    print("counts", " ".join(f"d{d}={counts[d]}" for d in sorted(counts)))
    print("classification: 4 reflections, 11 imprimitive, 4 without a 23-adic lift")
    print("conditional conclusion: no minimal fixed algebraic branch of degree 18")


if __name__ == "__main__":
    main()
