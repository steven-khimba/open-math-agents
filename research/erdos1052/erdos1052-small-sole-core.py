"""Classify small sole repeated odd cores and restrict the exceptional core 5^4."""

import importlib.util
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from pathlib import Path


MAX_HORIZON = 300_000_000_000_000


def load_prime_filter():
    path = Path(__file__).with_name("erdos1052-pure-forest-gap.py")
    spec = importlib.util.spec_from_file_location("forest_gap", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.could_be_prime


could_be_prime = load_prime_filter()


def factor_counts(n):
    result = Counter()
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            result[d] += 1
        d = 3 if d == 2 else d + 2
    if n > 1:
        result[n] += 1
    return result


def forced_closure(r, exponent, seed=None):
    """Follow successors from the repeated component and, if supplied, the dyadic seed."""
    power = r**exponent
    frontier = [power + 1] if seed is None else [power + 1, seed]
    simple = set()
    width = used = 0
    while frontier:
        factors = factor_counts(frontier.pop())
        width += factors.pop(2, 0)
        used += factors.pop(r, 0)
        if used > exponent:
            return None
        for p, multiplicity in factors.items():
            if multiplicity > 1 or p in simple:
                return None
            simple.add(p)
            frontier.append(p + 1)
    return simple, exponent - used, width


def next_vertices(r, debt, unavailable, roots, seen, horizon):
    for size in range(len(roots) + 1):
        for children in combinations(roots, size):
            odd_part = prod(children)
            for charge in range(debt + 1):
                if 2 * odd_part > horizon + 1:
                    break
                twos = max(1, ((seen + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    p = successor - 1
                    if p not in unavailable and could_be_prime(p):
                        yield p, children, charge, twos
                    successor *= 2
                    twos += 1
                odd_part *= r


def exclude_large_a(r, exponent, closure, minimum=4, odd_seed_roots_mod_sixteen=False,
                    max_horizon=MAX_HORIZON):
    simple, debt, width = closure
    power = r**exponent
    fixed_abundance = Fraction(power + 1, power) * prod(Fraction(p + 1, p) for p in simple)
    ceiling = 2 / fixed_abundance
    if ceiling <= 1:
        return 0, 0

    unavailable = simple | {r}
    stack = [(2, Fraction(1), (), debt, width)]
    visited = greatest_horizon = 0
    while stack:
        seen, weight, roots, remaining, width = stack.pop()
        visited += 1
        minimum_a = max(minimum, width - 1)
        target = ceiling * Fraction(2**minimum_a, 2**minimum_a + 1)
        assert weight < target, (r, exponent, seen, weight, roots)
        deficit = 1 - weight / target
        horizon = int(Fraction(2 * len(roots) + 8 + 2 * remaining) / deficit) + 1
        assert horizon <= max_horizon, (r, exponent, seen, horizon)
        if horizon <= seen:
            continue
        greatest_horizon = max(greatest_horizon, horizon)
        for p, children, charge, twos in next_vertices(r, remaining, unavailable, roots, seen, horizon):
            if odd_seed_roots_mod_sixteen and p % 3 == 2 and p % 16 != 1:
                continue
            next_weight = weight * Fraction(p + 1, p)
            if next_weight < ceiling:
                next_roots = tuple(sorted([q for q in roots if q not in children] + [p]))
                stack.append((p, next_weight, next_roots, remaining - charge, width + twos))
    return visited, greatest_horizon


def exact_solution(r, exponent, a):
    seed = 2**a + 1
    closure = forced_closure(r, exponent, seed)
    if closure is None:
        return None
    simple, remaining, width = closure
    if remaining or width != a + 1:
        return None
    n = 2**a * r**exponent * prod(simple)
    assert seed * (r**exponent + 1) * prod(p + 1 for p in simple) == 2 * n
    return n


def restrict_fifth_core():
    small = [
        (a, n) for a in range(1, 30)
        if (n := exact_solution(5, 4, a)) is not None
    ]
    assert small == [(18, 146361946186458562560000)]

    # The partial seed 2^d+1 is forced whenever a/d is an odd integer.
    stats = []
    for divisor, minimum in ((1, 5), (6, 30), (10, 10)):
        closure = forced_closure(5, 4, 2**divisor + 1)
        assert closure is not None
        stats.append(exclude_large_a(5, 4, closure, minimum))
    assert [states for states, _ in stats] == [176, 19590, 14]

    # When 4 divides a, the unique simple prime equal to 2 mod 3 is a
    # seed prime, and every seed prime is 1 mod 16.
    core = forced_closure(5, 4)
    assert core is not None
    states, horizon = exclude_large_a(5, 4, core, 30, odd_seed_roots_mod_sixteen=True)
    assert states == 253

    print(f"Core 5^4 at a < 30: {small}.")
    print("For core 5^4, any further case requires a = 2 mod 4 and gcd(a, 15) = 1.")
    print(f"Excluded 4 dividing a in {states} states, horizon {horizon}.")


def verify():
    primes = [p for p in range(3, 201, 2) if all(p % d for d in range(2, isqrt(p) + 1))]
    cases = [(r, e) for r in primes for e in (2, 3, 4) if (r, e) != (5, 4)]
    assert len(cases) == 134
    solutions = []
    checked = Counter()
    visited = greatest_horizon = 0
    for r, exponent in cases:
        core = forced_closure(r, exponent)
        if core is None:
            checked["closure contradiction"] += 1
            continue
        for a in range(1, 4):
            if (n := exact_solution(r, exponent, a)) is not None:
                solutions.append(n)
        states, horizon = exclude_large_a(r, exponent, core)
        checked["adaptive search" if states else "fixed abundance overshoot"] += 1
        visited += states
        greatest_horizon = max(greatest_horizon, horizon)

    assert solutions == [90]
    print(f"Checked {len(cases)} sole repeated cores: {dict(checked)}.")
    print(f"Visited {visited} states; largest horizon {greatest_horizon}.")
    print(f"Unitary perfect numbers in these cores: {solutions}.")
    restrict_fifth_core()


if __name__ == "__main__":
    verify()
