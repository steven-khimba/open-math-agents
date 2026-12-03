#!/usr/bin/env python3
"""Replay the numerical checks for large-q-audit.md with exact arithmetic."""

import argparse
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def charged_excess(q):
    return F(4 * q, 3 * (q - 1) ** 2)


def check_neutral_and_unpinned():
    tail = F(12285, 12281)
    m31 = F(256, 243)
    m127 = F(512, 507)
    m7 = F(16, 13) * F(104, 103) * F(824, 822)

    assert F(64, 127) + F(64, 507) + F(256, 765) < F(31, 32)
    u = F(1, 64)
    assert F(31, 32) / (1 - F(31, 32) * u) < F(63, 64)
    assert 1 - u**2 / (1 - u) > F(63, 64)
    main31 = F(32, 31) * F(62, 61) * F(488, 487) * F(3896, 3894)
    main127 = F(128, 127) * F(4064, 4062)
    assert main31 == F(2048, 1947)
    assert F(32, 31) * F(248, 246) < main31
    assert F(32, 31) * F(62, 61) * F(1952, 1950) < main31
    assert main127 == F(2048, 2031)
    assert main31 * main127 * tail < F(256, 241)

    minimum = F(1280, 1025)
    assert F(8, 7) * F(98, 96) * m31 * m127 * tail < minimum
    assert F(16, 13) * F(32, 31) > F(5, 4)
    assert F(16, 13) * F(494, 492) * m127 * tail < minimum
    assert F(16, 13) * F(104, 103) * F(128, 127) > F(5, 4)
    assert m7 * tail < minimum

    odd_cap = F(64, 51) * m31 * m127 * F(256, 255)
    assert odd_cap == F(2147483648, 1602229005)
    assert F(8, 7) * F(56, 54) < F(64, 51)
    assert F(32, 31) * F(248, 246) < m31
    assert charged_excess(13) - F(1, 12) == F(1, 27)
    q11 = F(22, 10) * F(13, 3 * 120) - F(2, 174)
    assert q11 == F(3547, 52200)
    excesses = {7: F(7, 27), 11: q11, 13: F(1, 27), 17: charged_excess(17)}
    for q, excess in excesses.items():
        seed = F(33, 32) if q == 11 else F(129, 128)
        cap = odd_cap / F(64, 51) if q == 7 else odd_cap
        assert seed * (1 + F(1, q**2)) * cap / (1 - excess) < F(3, 2)

    unpinned_cap = m7 * m31 * m127 * tail
    assert unpinned_cap == F(2348810240, 1771669341)
    assert F(16, 13) * F(182, 180) < m7
    assert F(8, 7) * F(56, 54) < m7
    assert all((6 * p - 1) % 16 != 1 for p in (7, 13, 31, 61, 103, 127))
    excesses[17] = F(34, 16) * F(19, 3 * 288)
    excesses[19] = charged_excess(19)
    for q, excess in excesses.items():
        cap = unpinned_cap / m7 if q == 7 else unpinned_cap
        correction = F(4, 3) * F(66, 65) * F(257, 256) * (1 + F(1, q**2))
        assert correction * cap / (1 - excess) < 2
    print("Neutral-packet, odd-a, and unpinned inequalities verified")


def check_t1():
    tail = F(12285, 12281)
    m31 = F(256, 243)
    m127 = F(512, 507)
    caps = [
        m31 * m127 * tail,
        F(8, 7) * F(224, 222) * m31 * m127 * tail,
        F(16, 13) * F(1664, 1662) * F(128, 127) * F(4064, 4062) * tail,
        F(16, 13) * F(104, 103) * F(824, 822) * tail,
    ]
    q = 436
    common = (1 + F(1, 2**22)) * (1 + F(1, q**2)) / (1 - charged_excess(q))
    assert all(cap * common < F(5, 4) for cap in caps)
    assert all(p % 3 == 2 or p % 5 == 4 for p in (11, 17, 19, 23, 29))
    composite_parents = (8 * 7 - 1, 2 * 13 - 1, 32 * 13 - 1, 2 * 127 - 1,
                         8 * 127 - 1, 2 * 103 - 1)
    assert all(not prime(p) for p in composite_parents)
    abundance_35713 = prod(F(p + 1, p) for p in (3, 5, 7, 13))
    assert (1 + F(1, 2**6)) * abundance_35713 == 2
    assert (2**10 + 1) % 25 == 0
    assert (2**14 + 1) == 5 * 29 * 113
    assert all(prime(p) and (p + 1) % 3 == 0 for p in (29, 113))
    assert (2**18 + 1) == 5 * 13 * 37 * 109
    assert 110 % 5 == 0 and 14 % 7 == 0
    assert abundance_35713 * F(38, 37) == F(4864, 2405) > 2
    print(f"t=1 inequalities verified for q >= 436 (largest cap {float(max(caps) * common):.10f})")


def check_core_inheritance():
    candidates = {
        23: {2: 5},
        41: {2: 29},
        53: {2: 5, 4: 17},
        83: {2: 5, 4: 17},
        97: {2: 5, 4: 233, 8: 17},
        257: {2: 5, 4: 17, 8: 1601, 16: 25409},
    }
    for q, witnesses in candidates.items():
        assert prime(q)
        needed = {e & -e for e in range(2, (q - 1) // 11 + 1, 2)}
        assert needed == witnesses.keys()
        for d, p in witnesses.items():
            assert p != q and prime(p) and p % 3 == 2
            assert pow(q, d, p) == p - 1
    assert all((q + 1) % 3 == 0 for q in (23, 41, 53, 83))
    assert (97 + 1) % 49 == 0
    assert (257 + 1) % (3 * 43) == 0
    assert (43 + 1) % 11 == 0 and (11 + 1) % 3 == 0
    assert (43**2 + 1) % 25 == 0 and (43**3 + 1) % 11 == 0
    assert (17 + 1) % 9 == 0 and (65537 + 1) % 9 == 0
    assert all(prime(q) for q in (17, 43, 65537))
    print("All stated low-level inherited divisibility witnesses verified")


def check_table(path):
    expected = {q for q in range(23, 436) if prime(q)}
    statuses = {}
    for line in path.read_text().splitlines():
        parts = line.split()
        if len(parts) < 5 or not parts[0].isdigit():
            continue
        q = int(parts[0])
        if q in expected and parts[1:4] == ["2mod4", "22", "2"]:
            assert q not in statuses and parts[4] in ("COMPLETE", "CAPPED")
            statuses[q] = parts[4]
            if parts[4] == "COMPLETE":
                assert "win [] cap []" in line
    assert statuses.keys() == expected
    capped = {q for q, status in statuses.items() if status == "CAPPED"}
    assert capped == {23, 41, 53, 83, 97}
    assert len(expected) == 76
    print("Archived t=1 table covers 76 primes: 71 complete and 5 inherited collisions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, help="Hargrave proofs/verify-H/table.out")
    args = parser.parse_args()
    check_neutral_and_unpinned()
    check_t1()
    check_core_inheritance()
    if args.table:
        check_table(args.table)
