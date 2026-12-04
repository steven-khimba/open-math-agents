"""Certify high-dyadic split-transfer gaps allowing full odd primaries."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
primary_factor = run_path(str(DIRECTORY / "erdos1052-primary-chain-terminal-probe.py"))["primary_factor"]
interval_operations = run_path(str(DIRECTORY / "erdos1052-prime-transfer-intervals.py"))
union = interval_operations["union"]
intersection = interval_operations["intersection"]

# Half-open gaps for pure full-primary forests omitting base 3, in thousandths.
PURE_GAPS = (
    (1001, 1007), (1009, 1032), (1034, 1040), (1042, 1049), (1052, 1057),
    (1060, 1062), (1063, 1066), (1069, 1070), (1071, 1142), (1144, 1147),
    (1149, 1151), (1153, 1157), (1158, 1179), (1184, 1185), (1188, 1189),
    (1193, 1194), (1197, 1199), (1203, 1204), (1222, 1223), (1227, 1229),
    (1232, 1240), (1245, 1252), (1253, 1254), (1255, 1270), (1273, 1280),
    (1287, 1289), (1298, 1299), (1309, 1312), (1319, 1320), (1334, 1338),
    (1347, 1349), (1357, 1359), (1368, 1369), (1378, 1380), (1382, 2000),
)
GAPS_WITHOUT_7 = (
    (1001, 1007), (1009, 1032), (1034, 1040), (1042, 1049), (1052, 1057),
    (1060, 1062), (1063, 1066), (1069, 1070), (1071, 2000),
)
GAPS_WITHOUT_31_AND_61 = (
    (1001, 1007), (1009, 1142), (1144, 1147), (1149, 1151), (1153, 1157),
    (1158, 1230), (1232, 1240), (1245, 1252), (1253, 1254), (1255, 1280),
    (1281, 1286), (1287, 1289), (1291, 1296), (1298, 1299), (1301, 2000),
)
FIXED_CASES = (
    (Fraction(4, 3), (3,), PURE_GAPS),
    (Fraction(32, 27), (3, 7), GAPS_WITHOUT_7),
    (Fraction(256, 243), (3, 31, 61), GAPS_WITHOUT_31_AND_61),
)
NO_3_OR_7_CAP = Fraction(16, 15) * Fraction(64, 63) * Fraction(192, 191)
NO_ROW_3_CAP = Fraction(4, 3) * NO_3_OR_7_CAP


def verify_gap(lower, upper, unavailable, *, horizon_limit=10**13):
    stack = [(3, Fraction(1), (), frozenset(unavailable))]
    visited = 0
    while stack:
        last, abundance, heads, occupied = stack.pop()
        visited += 1
        assert abundance < lower, (lower, upper, abundance)
        cutoff = max(last, int(abundance / (upper - abundance)))
        tail_cost = 2 * len(heads) + 8
        horizon = int(Fraction(tail_cost) / (1 - abundance / lower)) + 1
        assert horizon <= horizon_limit, (lower, upper, horizon)
        if horizon <= cutoff:
            continue
        for count in range(len(heads) + 1):
            for children in combinations(heads, count):
                odd_part = prod(children)
                # With base 3 unavailable, every pure row and child is 1 mod 3.
                cost = max(1, ((cutoff + 1) // odd_part).bit_length())
                successor = odd_part << (cost | 1)
                while successor <= horizon + 1:
                    row = successor - 1
                    successor *= 4
                    primary = primary_factor(row)
                    if primary is None or primary[0] in occupied:
                        continue
                    weight = abundance * Fraction(row + 1, row)
                    if weight < upper:
                        next_heads = tuple(head for head in heads if head not in children) + (row,)
                        stack.append((row, weight, next_heads, occupied | {primary[0]}))
    return visited


def excluded_intervals(inflation):
    tail_scale = 1 + Fraction(1, 3**10)
    tail_ranges = [(inflation * tail_scale * Fraction(a, 1000), Fraction(b, 1000))
                   for a, b in PURE_GAPS]
    excluded = union(tail_ranges + [(inflation * NO_ROW_3_CAP, Fraction(2))])
    for scale, _, bounds in FIXED_CASES:
        gaps = [(scale * inflation * Fraction(a, 1000), scale * Fraction(b, 1000))
                for a, b in bounds]
        cases = union(gaps + [(Fraction(1), scale)])
        excluded = intersection(excluded, cases)
    return excluded


def verify_odd_prime_census():
    limit = 1048577
    primes = bytearray(b"\x01") * (limit + 1)
    primes[0:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if primes[prime]:
            primes[prime * prime::prime] = b"\x00" * ((limit - prime * prime) // prime + 1)
    coarse = tuple((Fraction(low, 1000), Fraction(high, 1000)) for low, high in PURE_GAPS)
    tested = visits = 0
    for q in range(127, limit + 1):
        if not primes[q] or q % 3 != 2:
            continue
        target = Fraction(3 * q, 2 ** (q.bit_length() + 1))
        if target <= 1 or any(lower < target < upper for lower, upper in coarse):
            continue
        tested += 1
        for bits in range(12, 49, 4):
            lower = target - Fraction(1, 2**bits)
            if lower <= 1:
                continue
            try:
                visits += verify_gap(lower, target, (3, q), horizon_limit=10**18)
            except AssertionError:
                continue
            break
        else:
            raise AssertionError((q, target))
    assert (tested, visits) == (8795, 812267)
    print(f"Odd-exponent census through {limit}: {tested} pointwise gaps in {visits} successful states.")


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="Print exact open exclusion intervals")
    parser.add_argument("--odd-census", action="store_true", help="Check the odd-exponent prime-transfer census")
    args = parser.parse_args()
    visited = sum(verify_gap(Fraction(a, 1000), Fraction(b, 1000), unavailable)
                  for _, unavailable, bounds in FIXED_CASES for a, b in bounds)
    assert 3**3 + 1 == 4 * 7 and 3**5 + 1 == 4 * 61 and 61 + 1 == 2 * 31
    assert 3**7 + 1 == 4 * 547 and 547 + 1 == 4 * 137 and (137 + 1) % 3 == 0
    assert 3**9 + 1 == 4 * 7 * 19 * 37 and (37 + 1) % 19 == 0
    assert all(primary_factor(p) == (p, 1) for p in (7, 19, 31, 37, 61, 137, 547))
    assert 17 + 1 == 2 * 9 and 9 + 1 == 2 * 5 and (5 + 1) % 3 == 0
    assert 17**2 + 1 == 2 * 5 * 29 and (29 + 1) % 5 == 0
    assert 17**3 + 1 == 2 * 27 * 7 * 13 and (13 + 1) % 7 == 0
    assert all(primary_factor(p) == (p, 1) for p in (5, 7, 13, 17, 29))
    inflation = Fraction(10000, 9999)
    assert Fraction(23, 22) * NO_ROW_3_CAP < Fraction(512, 257)
    assert Fraction(4, 3) * Fraction(34, 33) * Fraction(1382, 1000) * Fraction(23, 22) < Fraction(512, 257)
    assert Fraction(32, 17)**2 > 2
    intervals = excluded_intervals(inflation)
    length = sum((end - start for start, end in intervals), Fraction(0))
    assert len(intervals) == 69 and length == Fraction(175074662237, 295215475500)
    print(f"Verified {sum(len(bounds) for _, _, bounds in FIXED_CASES)} full-primary gaps in {visited} states.")
    print(f"Exclusions: {len(intervals)} intervals with length {length} ({float(length):.2%}).")
    if args.list:
        for start, end in intervals:
            print(f"({start}, {end})")
    if args.odd_census:
        verify_odd_prime_census()


if __name__ == "__main__":
    main()
