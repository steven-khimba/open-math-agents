"""Replay the fixed-Q transfer table and bounded closure calculations.

This verifies the finite reduction after F <= 29; it does not prove that
reduction, construct a unitary perfect number, or establish the global bound.
"""

from itertools import product
from math import isqrt


Q = (7, 19, 31, 37, 271, 387631, 755551)
EDGES = {
    (19, 7): (3, 3), (19, 37): (18, 1), (19, 271): (15, 1),
    (19, 755551): (377775, 1),
    (31, 7): (3, 2), (31, 19): (3, 1), (31, 37): (2, 1),
    (31, 387631): (12921, 1), (31, 755551): (75555, 1),
    (37, 19): (1, 1), (37, 31): (3, 1), (37, 387631): (193815, 1),
    (271, 7): (3, 1), (271, 31): (5, 1),
    (387631, 7): (1, 1), (387631, 19): (3, 1),
    (387631, 37): (18, 1), (387631, 271): (135, 1),
    (387631, 755551): (377775, 1),
    (755551, 7): (1, 1), (755551, 37): (3, 1), (755551, 271): (15, 1),
}


def distinct_prime_factors(n):
    factors = []
    divisor = 2
    while divisor <= isqrt(n):
        if n % divisor == 0:
            factors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def order(base, prime):
    assert pow(base, prime - 1, prime) == 1
    result = prime - 1
    for divisor in distinct_prime_factors(result):
        while result % divisor == 0 and pow(base, result // divisor, prime) == 1:
            result //= divisor
    return result


def valuation(n, prime):
    count = 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def check_edges():
    observed = {}
    for source, target in product(Q, repeat=2):
        if source == target:
            continue
        multiplicative_order = order(source, target)
        if multiplicative_order % 2:
            continue
        d = multiplicative_order // 2
        assert pow(source, d, target) == target - 1
        exponent = 1
        while pow(source, d, target ** (exponent + 1)) == target ** (exponent + 1) - 1:
            exponent += 1
        observed[source, target] = (d, exponent)
    assert observed == EDGES, (observed, EDGES)


def incoming(source, target, exponent):
    edge = EDGES.get((source, target))
    if edge is None:
        return 0
    d, baseline = edge
    if exponent % d or (exponent // d) % 2 == 0:
        return 0
    return baseline + valuation(exponent // d, target)


def check_closed_vectors():
    expected = {
        (0, 0): [(3, 1, 2, 2, 1, 1, 1)],
        (1, 0): [(3, 2, 2, 2, 1, 1, 1)],
        (0, 1): [],
    }
    for (binary19, binary37), wanted in expected.items():
        solutions = []
        for f19, f31, f37, f271 in product(range(1, 30), range(1, 30), range(1, 30), (1, 2)):
            exponents = {19: f19, 31: f31, 37: f37, 271: f271,
                         387631: 1, 755551: 1}
            supplied = {p: 1 for p in Q}
            supplied[31] += 1
            supplied[19] += binary19
            supplied[37] += binary37
            for (source, target), _ in EDGES.items():
                supplied[target] += incoming(source, target, exponents[source])
            if all(supplied[p] == exponent for p, exponent in exponents.items()):
                assert 1 <= supplied[7] <= 29
                solutions.append(tuple(supplied[p] for p in Q))
        assert solutions == wanted, ((binary19, binary37), solutions)


def check_child_network():
    children = (5, 13, 17, 43, 137, 181, 3373, 3461)
    # Only 43 can occur in 2^a+1 when a is odd.
    assert {p for p in children if order(2, p) % 4 == 2} == {43}
    assert order(2, 43) == 14 and pow(2, 7, 43**2) != 43**2 - 1
    child_inputs = {p: 0 for p in children}
    for source, exponent in ((7, 3), (19, 2), (31, 2), (37, 2),
                             (271, 1), (387631, 1), (755551, 1)):
        value = source**exponent + 1
        for target in children:
            child_inputs[target] += valuation(value, target)
    assert set(child_inputs.values()) == {1}, child_inputs
    candidate_sources = {}
    for source, target in product(children, repeat=2):
        if source == target:
            continue
        n = order(source, target)
        if n % 2:
            continue
        d = n // 2
        assert pow(source, d, target**3) != target**3 - 1
        if target == 3373:
            candidate_sources[source] = d
    assert candidate_sources == {5: 1686, 13: 1686, 17: 1686,
                                 43: 562, 137: 1686, 181: 1686}
    assert order(43, 37) == 4 and 562 % 4 == 2 and 1124 % 4 == 0


def main():
    check_edges()
    check_closed_vectors()
    check_child_network()
    print("Verified fixed-Q order/LTE edges, bounded closure systems and child-network orders")


if __name__ == "__main__":
    main()
