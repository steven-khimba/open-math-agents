#!/usr/bin/env python3
"""Replay for the uniform-bound boundary/depth gap audit.

This checks three independent items.

1. The boundary parameters of the five known unitary perfect numbers.
2. The finite-forest inequality used in the two-arm reduction, exhaustively
   for every increasing-labelled rooted forest through eight vertices.
3. An exact depth-ten simple-prime chain with one terminal.  Every displayed
   simple successor is closed, and its root divides a binary seed.

The chain is a local ledger fragment, not a unitary perfect number.  The
replay deliberately checks only the hypotheses claimed in the accompanying
note.
"""

from __future__ import annotations

from itertools import product
from math import ceil

from sympy import factorint, isprime


KNOWN = [
    6,
    60,
    90,
    87360,
    146361946186458562560000,
]

# Listed from the terminal towards the seed root.  For i > 0,
# CHAIN[i] + 1 = 2^COSTS[i-1] * CHAIN[i-1].
CHAIN = [
    3,
    383,
    1531,
    3061,
    6121,
    12241,
    391711,
    51342344191,
    1642955014111,
    3285910028221,
]
COSTS = [7, 2, 1, 1, 1, 5, 17, 5, 1]
SEED_EXPONENT = 328591002822


def analyse_unitary(n: int) -> dict[str, object]:
    fac = {int(p): int(e) for p, e in factorint(n).items()}
    assert product_int(p**e + 1 for p, e in fac.items()) == 2 * n

    simple = {p for p, e in fac.items() if p != 2 and e == 1}
    repeated = {p for p, e in fac.items() if p != 2 and e >= 2}
    children = {p: [] for p in simple}
    suppliers = {q: [] for q in simple}

    for p, e in fac.items():
        successor = p**e + 1
        for q in simple:
            if successor % q == 0:
                assert (successor // q) % q != 0, (n, p, q)
                suppliers[q].append(p)

    for q, incoming in suppliers.items():
        assert len(incoming) == 1, (n, q, incoming)
        supplier = incoming[0]
        if supplier in simple:
            children[supplier].append(q)

    terminals = sorted(p for p in simple if not children[p])
    supplied = {q for values in children.values() for q in values}
    roots = sorted(simple - supplied)

    def depth(p: int) -> int:
        return 1 + max((depth(q) for q in children[p]), default=0)

    maximum_depth = max((depth(p) for p in roots), default=0)
    return {
        "n": n,
        "simple": len(simple),
        "repeated": len(repeated),
        "terminals": terminals,
        "depth": maximum_depth,
        "K": len(repeated) + len(terminals),
        "j": len(simple) - maximum_depth,
    }


def product_int(values) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def root_terminal_paths(parents: tuple[int | None, ...]) -> list[tuple[int, ...]]:
    n = len(parents)
    children = [[] for _ in range(n)]
    for child, parent in enumerate(parents):
        if parent is not None:
            children[parent].append(child)
    terminals = [v for v in range(n) if not children[v]]
    paths = []
    for terminal in terminals:
        upward = [terminal]
        while parents[upward[-1]] is not None:
            upward.append(parents[upward[-1]])
        paths.append(tuple(reversed(upward)))
    return paths


def verify_forest_inequality(max_vertices: int = 8) -> int:
    """Exhaust the increasing-labelled forests used by the ancestry proof."""
    checked = 0
    for n in range(1, max_vertices + 1):
        choices = [tuple(range(v + 1, n)) + (None,) for v in range(n)]
        for parents in product(*choices):
            paths = root_terminal_paths(parents)
            longest = max(paths, key=len)
            j = n - len(longest)
            terminals = len(paths)
            if terminals == 1:
                assert j == 0
            else:
                longest_set = set(longest)
                other_off_path = [
                    len(set(path) - longest_set)
                    for path in paths
                    if path != longest
                ]
                assert max(other_off_path) >= ceil(j / (terminals - 1)), (
                    parents,
                    paths,
                    j,
                )
            checked += 1
    return checked


def verify_local_chain() -> None:
    assert len(COSTS) + 1 == len(CHAIN)
    assert all(isprime(p) for p in CHAIN)
    for child, parent, cost in zip(CHAIN, CHAIN[1:], COSTS):
        assert parent + 1 == (1 << cost) * child

    root = CHAIN[-1]
    assert pow(2, SEED_EXPONENT, root) == root - 1
    # The seed supplies exactly the one copy required by a simple root.
    assert (pow(2, SEED_EXPONENT, root * root) + 1) % (root * root) != 0
    assert len(CHAIN) == 10


def main() -> None:
    expected = {
        6: (1, 1, 0),
        60: (1, 2, 0),
        90: (2, 1, 0),
        87360: (2, 2, 2),
        146361946186458562560000: (5, 3, 7),
    }
    for n in KNOWN:
        row = analyse_unitary(n)
        assert (row["K"], row["depth"], row["j"]) == expected[n]
        print(row)

    checked = verify_forest_inequality()
    print(f"forest inequality: {checked} labelled forests checked")

    verify_local_chain()
    print(
        "local chain: depth=10 terminals=1 repeated=0 K=1 "
        f"root={CHAIN[-1]} seed_exponent={SEED_EXPONENT}"
    )
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
