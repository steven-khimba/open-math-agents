#!/usr/bin/env python3
"""Replay joint binary/core restrictions in the residual R1 family."""

import argparse
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parent
PACKETS = run_path(str(ROOT / "r1-aurifeuillean-charge-check.py"))
CORE = run_path(str(ROOT / "r1-core-charge-check.py"))
PACKET_EXCLUSIONS = {
    11: (30, 32, 39),
    19: (19, 23, 27, 31),
    23: (32, 34, 36, 38, 42, 51),
    41: (30, 33, 36, 44, 47, 50),
    53: (78, 82, 89, 96, 100, 103, 104, 107, 111, 114, 115, 122, 126),
}
CORE_EXCLUSIONS = {
    (11, 37): 39, (17, 31): 144, (19, 20): 10, (19, 24): 6,
    (19, 28): 11, (19, 32): 570, (23, 40): 2, (41, 39): 2,
    (41, 53): 6, (53, 118): 23, (53, 125): 115,
}
CORE_FAMILY_EXCLUSIONS = {
    (17, 33): (10**6, 1, 3, 693),
    (17, 34): (10**5, 8, 355, 5807),
    (17, 43): (10**5, 5, 79, 8907),
    (17, 44): (10**5, 0, 0, 0),
    (17, 45): (10**5, 5, 139, 3266),
    (17, 54): (10**5, 3, 32, 11699),
    (17, 55): (10**5, 0, 0, 0),
    (17, 56): (10**5, 4, 45, 22051),
    (17, 57): (10**5, 21, 762, 51405),
    (17, 65): (10**5, 0, 0, 0),
    (17, 66): (10**5, 12, 161, 70299),
    (17, 67): (10**5, 0, 0, 0),
    (17, 68): (10**5, 15, 368, 13706),
    (17, 77): (10**5, 1, 6, 941),
    (17, 78): (10**5, 0, 0, 0),
    (17, 79): (10**5, 10, 88, 70655),
    (17, 80): (10**5, 33, 127, 11094),
    (17, 88): (10**6, 0, 0, 0),
    (17, 89): (10**6, 6, 841, 79039),
    (17, 90): (10**5, 0, 0, 0),
    (17, 91): (10**5, 40, 920, 172135),
    (17, 100): (10**5, 6, 23, 10103),
    (17, 101): (10**5, 0, 0, 0),
}
CHARGE_RANGES = {
    11: (30, 41), 17: (31, 102), 19: (19, 36),
    23: (32, 53), 41: (30, 58), 53: (78, 129),
}


def prefix_cache(least):
    @lru_cache(maxsize=64)
    def prefixes(q, multiplier, charge):
        if charge == 0:
            return [frozenset()]
        target = PACKETS["lane"](q, charge, multiplier)
        rows = PACKETS["packet_prefixes"](q, charge, target, least)
        return PACKETS["inclusion_minimal"](rows)

    return prefixes


@lru_cache(maxsize=2)
def prefixes_for_cutoff(cutoff):
    return prefix_cache(PACKETS["least_factors"](cutoff))


def binary_constraints(q, w, prefixes):
    lane = PACKETS["lane"]
    cap = PACKETS["NORMALIZATION_CAP"]
    gain = lane(q, w) * Fraction(5, 8)
    if gain <= 1:
        return [], set()
    assert gain < Fraction(5, 4) / cap, "this replay requires divided positivity"
    divided, untouched = (PACKETS["available_lanes"](q, w, c) for c in (5, 1))

    witness = PACKETS["find_disjoint_triple"]
    possibilities = []
    required = None
    for u, ru in divided.items():
        for v, rv in untouched.items():
            residual = w - u - v
            if residual < 0 or (q == 53 and u == 1) or (q == 17 and v == 1):
                continue
            rq = lane(q, residual) if residual else 1
            if ru * rv * rq > gain * cap**3:
                continue
            left = prefixes(q, 5, u)
            right = prefixes(q, 1, v)
            rest = prefixes(q, 1, residual) if left and right else []
            first = witness(left, right, rest)
            if first is None:
                continue
            possibilities.append((u, v, residual))
            required = set(first) if required is None else required & first
            for prime in sorted(required):
                filtered = ([row for row in rows if prime not in row]
                            for rows in (left, right, rest))
                if witness(*filtered) is not None:
                    required.remove(prime)
    return possibilities, required or set()


def replay_core_family(q, w, prefixes):
    _, expected_triples, expected_rows, expected_nodes = CORE_FAMILY_EXCLUSIONS[q, w]
    possibilities, _ = binary_constraints(q, w, prefixes)
    assert len(possibilities) == expected_triples, (q, w, possibilities)
    rows = set()
    for u, v, r in possibilities:
        left, right, rest = prefixes(q, 5, u), prefixes(q, 1, v), prefixes(q, 1, r)
        for a in left:
            for b in right:
                if a.isdisjoint(b):
                    pair = a | b
                    rows.update(pair | c for c in rest if pair.isdisjoint(c))
    unions = PACKETS["inclusion_minimal"](rows)
    assert len(unions) == expected_rows, (q, w, len(unions))
    total_nodes = 0
    for row in unions:
        nodes, exponents = CORE["integer_search"](q, w, row)
        assert not exponents, (q, w, row, exponents)
        total_nodes += nodes
    assert total_nodes == expected_nodes, (q, w, total_nodes)
    print(f"q={q}, w={w}: {len(unions)} separate core replays fail in {total_nodes} prefixes.",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int, choices=(11, 17, 19, 23, 41, 53), nargs="?", default=17)
    parser.add_argument("w", type=int, nargs="?", default=31)
    parser.add_argument("--core", action="store_true", help="replay the uncapped core search")
    parser.add_argument("--verify-low", action="store_true", help="replay all listed exclusions")
    args = parser.parse_args()
    if args.verify_low:
        for (q, w), (cutoff, *_) in CORE_FAMILY_EXCLUSIONS.items():
            replay_core_family(q, w, prefixes_for_cutoff(cutoff))
        prefixes = prefixes_for_cutoff(PACKETS["N"])
        for q, charges in PACKET_EXCLUSIONS.items():
            for w in charges:
                possibilities, _ = binary_constraints(q, w, prefixes)
                assert not possibilities, (q, w, possibilities)
                print(f"q={q}, w={w}: no disjoint packet prefixes.", flush=True)
        for (q, w), expected_nodes in CORE_EXCLUSIONS.items():
            possibilities, required = binary_constraints(q, w, prefixes)
            assert possibilities and required, (q, w)
            nodes, exponents = CORE["integer_search"](q, w, required)
            assert nodes == expected_nodes and not exponents, (q, w, nodes, exponents)
            print(f"q={q}, w={w}: {nodes} core prefixes fail.", flush=True)
        known = {17: {32}, 53: {81, 85, 92, 93}}
        for q, (start, stop) in CHARGE_RANGES.items():
            excluded = set(PACKET_EXCLUSIONS.get(q, ())) | known.get(q, set())
            excluded |= {w for base, w in CORE_EXCLUSIONS if base == q}
            excluded |= {w for base, w in CORE_FAMILY_EXCLUSIONS if base == q}
            for w in range(start, stop):
                assert w in excluded or PACKETS["lane"](q, w) <= Fraction(8, 5), (q, w)
        return
    case = (args.q, args.w)
    if case in CORE_FAMILY_EXCLUSIONS:
        cutoff = CORE_FAMILY_EXCLUSIONS[case][0]
        replay_core_family(*case, prefixes_for_cutoff(cutoff))
        return
    prefixes = prefixes_for_cutoff(PACKETS["N"])
    possibilities, required = binary_constraints(args.q, args.w, prefixes)
    print(f"q={args.q}, w={args.w}: charges={possibilities}, mandatory={sorted(required)}",
          flush=True)
    if (args.q, args.w) == (17, 31):
        assert possibilities == [(8, 23, 0)]
        assert required == {67, 271, 577, 2311, 4621, 8191, 9241}
    if possibilities and (args.core or (args.q, args.w) == (17, 31)):
        nodes, exponents = CORE["integer_search"](args.q, args.w, required)
        print(f"Core replay: {nodes} prefixes, even exponents={sorted(exponents)}.", flush=True)
        if (args.q, args.w) == (17, 31):
            assert nodes == 144 and not exponents


if __name__ == "__main__":
    main()
