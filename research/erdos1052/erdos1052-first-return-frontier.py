#!/usr/bin/env python3
"""Replay the zero-evaluation inequality and the coarse-tail certificate."""

from fractions import Fraction
from math import prod
from random import Random


def evaluate(node):
    coefficient, selected, children = node
    child_values = [evaluate(child) for child in children]
    leading = coefficient * prod(child[0] for child in child_values)
    total_selected = int(selected) + sum(child[3] for child in child_values)
    if selected:
        return leading, -1, [leading], total_selected

    constant = coefficient * prod(child[1] for child in child_values) - 1
    frontier = [entry for child in child_values for entry in child[2]]
    if len(frontier) == 1:
        frontier = [leading]
    return leading, constant, frontier, total_selected


def random_tree(random, depth):
    coefficient = 2 * random.randrange(1, 6)
    count = random.randrange(4) if depth else 0
    children = [random_tree(random, depth - 1) for _ in range(count)]
    selected = not children or random.randrange(4) == 0
    return coefficient, selected, children


def check_frontier():
    random = Random(1052)
    for _ in range(500):
        forest = [random_tree(random, 4) for _ in range(random.randint(1, 3))]
        evaluations = [evaluate(root) for root in forest]
        leading = prod(item[0] for item in evaluations)
        constant = prod(item[1] for item in evaluations)
        private = [entry for item in evaluations for entry in item[2]]
        assert prod(private) <= leading
        selected = sum(item[3] for item in evaluations)
        nested = selected - len(private)
        assert Fraction(constant, leading)**2 <= (
            Fraction(1, 4**nested) * prod(Fraction(a - 1, a) for a in private)
        )

    print("Squared frontier and nesting inequality checked on 500 deterministic formal forests.")


def check_split_quarters(t, d, prime=3):
    exponent = 1 << t
    head_cut = exponent // 4
    max_cost = (prime**d - 1).bit_length() - 1
    threshold = d
    while prime**threshold * 2**max_cost <= 2 * 3**max_cost:
        threshold *= 2
    assert 4 * threshold <= head_cut
    frontier = (head_cut // threshold).bit_length() - 1
    assert frontier == t - 2 - (threshold.bit_length() - 1)

    # The necessary bound uses 2 log(4) < 3. Violate the weaker integer test.
    assert frontier**frontier >= 3**frontier * (prime**threshold + 1)
    print(f"Split-quarter profile excluded at E=2^{t}, d={d}, frontier >= {frontier}.")


if __name__ == "__main__":
    check_frontier()
    check_split_quarters(32, 32)
    check_split_quarters(64, 64)
    check_split_quarters(128, 128)
