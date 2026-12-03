#!/usr/bin/env python3
"""Replay the two pure arms obstruction below a charged Fermat root."""

from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
EXTRA_PRIMES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
SIDE_BOUND = 3_000_000
PRECISION = 160


@lru_cache(maxsize=None)
def next_residues(residues, gap):
    if gap % 2 == 0:
        return None
    r5, r7 = residues
    c5 = (r5 + 1) * pow(2, -gap, 5) % 5
    c7 = (r7 + 1) * pow(2, -gap, 7) % 7
    return (c5, c7) if 1 <= c5 <= 3 and 1 <= c7 <= 5 else None


@lru_cache(maxsize=16384)
def initial_residues(word, prime):
    residues = [(p, p) for p in range(1, prime)]
    positions = [i for i in range(word.bit_length()) if word >> i & 1]
    for previous, current in zip(positions, positions[1:]):
        inverse = pow(2, previous - current, prime)
        remaining = []
        for start, state in residues:
            child = (state + 1) * inverse % prime
            if 1 <= child <= prime - 1:
                remaining.append((start, child))
        residues = remaining
        if not residues:
            break
    return tuple(start for start, _ in residues)


def passes_prime(coefficient, left_word, right_word, prime):
    left = initial_residues(left_word, prime)
    right = initial_residues(right_word, prime)
    return any((coefficient * a * b - 1) % prime for a in left for b in right)

def passes_root(coefficient, left, right):
    return all(
        (coefficient * a * b - 1) % prime
        for a, b, prime in zip(left, right, (5, 7))
    )


def exhaust(side_product, charge, precision=PRECISION):
    denominator = 3**charge * side_product
    coefficient = 2 * denominator
    target = pow(denominator, -1, 1 << precision)
    residues = list(product(range(1, 4), range(1, 6)))
    states = [
        (1, 1, a, b, 0, 0) for a in residues for b in residues
        if passes_root(coefficient, a, b)
    ]
    for i in range(1, precision):
        successors = []
        bit = 1 << i
        for left, right, lr, rr, lpos, rpos in states:
            required = ((target - left * right) >> i) & 1
            for lmark in (0, 1):
                rmark = required ^ lmark
                new_lr = next_residues(lr, (i - lpos) % 12) if lmark else lr
                new_rr = next_residues(rr, (i - rpos) % 12) if rmark else rr
                if new_lr is None or new_rr is None:
                    continue
                new_left = left + bit * lmark
                new_right = right + bit * rmark
                if i >= 19 and i % 4 == 3 and not all(
                    passes_prime(coefficient, new_left, new_right, prime)
                    for prime in EXTRA_PRIMES
                ):
                    continue
                successors.append((
                    new_left, new_right, new_lr, new_rr,
                    i if lmark else lpos, i if rmark else rpos,
                ))
        states = successors
        if not states:
            return i + 1
    raise AssertionError((side_product, charge, len(states)))


if __name__ == "__main__":
    assert [exhaust(1, charge) for charge in range(1, 5)] == [22, 33, 43, 23]
    walk = run_path(str(Path(__file__).with_name("fermat-e11-high-spine.py")))
    sides = walk["side_sets"](walk["closures"](SIDE_BOUND), SIDE_BOUND)
    assert len(sides) == 15595
    maximum = max((exhaust(d, 1), d) for d in sides)
    assert maximum == (138, 87211), maximum
    print("All 15,595 side products closed; maximum precision 138 at D=87211.")
