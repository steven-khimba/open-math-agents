#!/usr/bin/env python3
"""Replay the restriction to pure powers of two for the 3^19 core."""

from fractions import Fraction
from math import isqrt, prod
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CORE = {5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917}
PATHS = {
    19: (70525124609, 5),
    21: (4485296422913, 10487, 23),
    23: (167772161, 27962027, 103, 13),
    25: (25991531462657, 165883, 367, 23),
    26: (76861124116481, 12810187352747, 37, 19, 5),
    36: (2748779069441, 7),
}
CAP = 2**47 + 256


def factor(n):
    factors = []
    d = 2
    while d <= isqrt(n):
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def core_replay():
    supplied = factor(3**19 + 1)
    ordinary = {p for p in supplied if p > 3}
    queue = list(ordinary)
    while queue:
        factors = factor(queue.pop() + 1)
        for p in factors:
            if p > 3:
                assert p not in ordinary
                ordinary.add(p)
                queue.append(p)
        supplied.extend(factors)
    assert ordinary == CORE
    assert supplied.count(3) == 5
    assert prod(supplied) == 2**23 * 3**5 * prod(CORE)


def partitions(total, least=2):
    if total == 0:
        yield ()
    for v in range(least, total + 1):
        if v != 3:
            for tail in partitions(total - v, v):
                yield (v, *tail)


def charge_replay():
    def L(v):
        return (3**v).bit_length() - 1

    def lane(v):
        return Fraction(3**v, 2**L(v))

    u = 1 + Fraction(1, 2**128)
    assert all(1 < lane(v) / u <= lane(v) * u < 2 for v in range(1, 15))
    for n, expected in [(9, [(2, 7), (9,)]), (14, [(2, 12), (7, 7), (14,)])]:
        assert all(lane(v) / u > lane(n) for v in (1, 3))
        possible = [
            p for p in partitions(n)
            if sum(map(L, p)) == L(n) and max(p) >= 4
        ]
        assert possible == expected
    mersenne_cap = Fraction(112, 111) * Fraction(12285, 12281)
    one = Fraction(18, 17) * (1 + Fraction(2, 66))
    two = (
        Fraction(30, 29) * (1 + Fraction(2, 114))
        * Fraction(42, 41) * (1 + Fraction(2, 162))
    )
    assert max(one, two) * mersenne_cap < lane(2) / u


def fermat_replay():
    with TemporaryDirectory() as directory:
        binary = Path(directory) / "scan"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-O3", "-std=c++20",
             str(ROOT / "scan.cpp"), "-o", str(binary)], check=True,
        )
        result = subprocess.run([str(binary)], check=True, capture_output=True, text=True)
    candidates = [tuple(map(int, row.split())) for row in result.stdout.splitlines()]
    assert candidates == [(t, path[0]) for t, path in PATHS.items()]
    for t, path in PATHS.items():
        assert path[0] % 3 == 2 and path[0] % (1 << (t + 2)) == 1
        assert pow(2, 1 << t, path[0]) == path[0] - 1
    for path in PATHS.values():
        assert all(factor(p) == [p] for p in path)
        assert all((parent + 1) % child == 0 for parent, child in zip(path, path[1:]))
        assert path[-1] in CORE

    assert Fraction(2, 2**47 + 1) + Fraction(2, 2**100) < Fraction(1, 2**46)
    assert Fraction(2, CAP + 1) + Fraction(2, 2**100) < Fraction(1, 2**46)
    gap = Fraction(1, 2**60)
    assert Fraction(10, 2**64) + Fraction(2, 2**100) < gap
    assert Fraction(20, 2**65 + 1) + Fraction(2, 2**100) < gap


def gap_replay():
    source = ROOT.parent / "e13-fermat" / "packet_gap.cpp"
    prefix = os.environ.get("GMP_PREFIX")
    flags = [f"-I{prefix}/include", f"-L{prefix}/lib"] if prefix else []
    with TemporaryDirectory() as directory:
        binary = Path(directory) / "packet_gap"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-O3", "-std=c++20", *flags,
             str(source), "-lgmpxx", "-lgmp", "-o", str(binary)],
            check=True,
        )
        cases = [
            (["46", "2000000", "0", "1", "0", "6", "2187", "2048"],
             "proved nodes=34649 splits=0 max_bits=52"),
            (["60", "5000000", "0", "1", "0", "9", "4782969", "4194304"],
             "proved nodes=2521197 splits=0 max_bits=62"),
        ]
        for arguments, expected in cases:
            result = subprocess.run(
                [str(binary), "19", *arguments],
                check=True, capture_output=True, text=True,
            )
            assert result.stdout.splitlines()[-1] == expected
            print(expected)


if __name__ == "__main__":
    core_replay()
    charge_replay()
    fermat_replay()
    gap_replay()
    print("3^19 large v2(a) restriction passed")
