"""Enumerate roots below 2^64 with few high descendants and small inputs."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import prod

from sympy import isprime, primerange

from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states
from h2_3e19_forced_terminal import FIXED_SIMPLE

BOUND = 1 << 64


@cache
def splits(inputs):
    result = set()
    for size in range(len(inputs) + 1):
        for selected in combinations(inputs, size):
            rest = list(inputs)
            for p in selected:
                rest.remove(p)
            result.add((selected, tuple(rest)))
    return tuple(result)


@cache
def forest(inputs, count):
    """Odd products of direct children, allowing repeated high primes for an upper set."""
    if not count:
        return (prod(inputs),)
    values = set()
    for selected, rest in splits(inputs):
        for size in range(1, count + 1):
            for child in tree(selected, size):
                for others in forest(rest, count - size):
                    product = child * others
                    if 2 * product <= BOUND:
                        values.add(product)
    return tuple(values)


@cache
def tree(inputs, size):
    values = set()
    for d in forest(inputs, size - 1):
        successor = 2 * d
        while successor <= BOUND:
            p = successor - 1
            if CUTOFF < p and p not in FIXED_SIMPLE and isprime(p):
                values.add(p)
            successor *= 2
    return tuple(values)


def verify_index_bounds(states, cap):
    """Check both cases using the previously established location bounds."""
    max_cost = max((a.numerator // 3**(12 - c)).bit_length() - 1 for _, c, a in states)
    scale = max(17 * a.denominator * 3**c for _, c, a in states)
    paid = sum((26, 38, 52, 62, 64, 64, 64, 80, 80))
    for j in range(9, cap):
        paid = 2 * paid + (scale * 3**(cap + j)).bit_length() - j
    index_limit = (max_cost + 23 + cap + paid) // 4

    # No prime below 2^64 can have dyadic cost 62, 63 or 64.
    for h, d, divisor in [(62, 1, 3), (62, 3, 11), (63, 1, 7), (64, 1, 3)]:
        assert ((d << h) - 1) % divisor == 0
    first = sum((26, 38, 52, 62)) + 61 * (cap - 5)
    final = first + (scale * 3**(2 * cap - 1)).bit_length() - (cap - 1)
    assert max_cost + 23 + cap + first + final < 4 * MIN_INDEX
    # Otherwise at most cap-2 high nonroots remain below 2^64.
    # The loss-58 records then require at least thirteen high vertices.
    small_roots = 13 - (cap - 2)
    weight_limit = (cap - 2 + 10) // small_roots
    return index_limit, weight_limit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weight", type=int, choices=range(1, 7), default=4)
    parser.add_argument("--max-index", type=int, default=627)
    args = parser.parse_args()
    if args.max_index < MIN_INDEX:
        parser.error("upper index must be at least 353")
    lower = PHASE_TWO_ABUNDANCE / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    states = list(prefix_states(CUTOFF, 12, lower, PHASE_TWO_ABUNDANCE, terminal_is_seed=True))
    assert len(states) == 11632
    pools = {tuple(sorted(ep)) + (3,) * c for ep, c, _ in states}
    assert max(map(len, pools)) == 10
    indices = list(primerange(MIN_INDEX, args.max_index + 1))
    counts = Counter()
    hits = set()
    for size in range(1, args.weight + 1):
        allowed = {group for pool in pools for k in range(args.weight + 1 - size)
                   for group in combinations(pool, k)}
        for inputs in allowed:
            for d in forest(inputs, size):
                q = 2 * d - 1
                if q % 16 != 1 or q >= BOUND or not isprime(q):
                    continue
                counts[size] += 1
                for index in indices:
                    if (q - 1) % (16 * index) == 0 and pow(16, index, q) == q - 1:
                        hits.add((index, q, size, inputs))
        print(size, len(allowed), counts[size], len(hits), flush=True)
    print(f"Checked {len(indices)} prime indices, {len(hits)} surviving allocations.")
    for hit in sorted(hits):
        print(hit)
    for cap in (11, 12):
        index_limit, weight_limit = verify_index_bounds(states, cap)
        if args.max_index >= index_limit and args.weight >= weight_limit:
            if not any(i <= index_limit and size + len(inputs) <= weight_limit
                       for i, _, size, inputs in hits):
                print(f"Excluded cap {cap} using index <= {index_limit} and weight <= {weight_limit}.")


if __name__ == "__main__":
    main()
