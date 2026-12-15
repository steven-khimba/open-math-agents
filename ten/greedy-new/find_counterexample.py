"""Reproduce the smallest discovered failure of raw reverse-greedy.

Rows are odd prime powers with distinct prime bases.  For a subset S, d(S)
is denominator minus numerator of (1/2) prod_{x in S} (x+1)/x in lowest
terms.  Raw reverse-greedy deletes the row that leaves minimum d.
"""

from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, prod

from sympy import primerange


def defect(rows):
    abundance = Fraction(1, 2)
    for row in rows:
        abundance *= Fraction(row + 1, row)
    assert abundance < 1
    return abundance.denominator - abundance.numerator


def path_cost(order):
    return max([1] + [defect(order[:i]) for i in range(1, len(order) + 1)])


def reverse_greedy(rows):
    remaining = tuple(rows)
    reverse_deletions = []
    while remaining:
        candidates = [remaining[:i] + remaining[i + 1 :] for i in range(len(remaining))]
        chosen = min(candidates, key=lambda state: (defect(state), state))
        deleted = next(x for x in remaining if x not in chosen)
        reverse_deletions.append(deleted)
        remaining = chosen
    order = tuple(reversed(reverse_deletions))
    return order, path_cost(order)


def exact_optimum(rows):
    scored = sorted((path_cost(order), order) for order in permutations(rows))
    return scored[0], scored


def prime_power_rows(limit):
    rows = []
    for prime in primerange(3, limit):
        value = prime
        while value < limit:
            rows.append((value, prime))
            value *= prime
    return sorted(rows)


def search(limit=500):
    tested = 0
    failures = []
    for labelled in combinations(prime_power_rows(limit), 3):
        rows = tuple(value for value, _ in labelled)
        bases = tuple(prime for _, prime in labelled)
        if len(set(bases)) < 3:
            continue
        if prod(x + 1 for x in rows) >= 2 * prod(rows):
            continue
        tested += 1
        greedy_order, greedy_cost = reverse_greedy(rows)
        (optimum, optimum_order), _ = exact_optimum(rows)
        if greedy_cost > optimum:
            failures.append((rows, optimum, optimum_order, greedy_cost, greedy_order))
    return tested, failures


def main():
    rows = (7, 41, 81)
    assert all(gcd(x, y) == 1 for x, y in combinations(rows, 2))
    assert [defect((x,)) for x in rows] == [3, 20, 40]
    assert [defect(pair) for pair in combinations(rows, 2)] == [17, 239, 13]
    assert defect(rows) == 11

    greedy_order, greedy_cost = reverse_greedy(rows)
    (optimum, optimum_order), all_orders = exact_optimum(rows)
    assert (greedy_order, greedy_cost) == ((41, 81, 7), 20)
    assert (optimum_order, optimum) == ((7, 41, 81), 17)

    tested, failures = search()
    assert failures == [(rows, 17, (7, 41, 81), 20, (41, 81, 7))]

    print("rows", rows)
    for size in range(4):
        for state in combinations(rows, size):
            abundance = Fraction(1, 2)
            for x in state:
                abundance *= Fraction(x + 1, x)
            print("state", state, "half_abundance", abundance, "defect", defect(state))
    print("orders")
    for cost, order in all_orders:
        print(order, cost)
    print("reverse_greedy", greedy_order, greedy_cost)
    print("optimum", optimum_order, optimum)
    print("exhaustive_distinct_base_prime_power_triples_below_500", tested)
    print("failures", len(failures), failures)


if __name__ == "__main__":
    main()
