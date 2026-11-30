"""Check two repeated odd primes through 1500, exponents 2–4, at most six terminals."""

from collections import Counter
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path


def load_helpers():
    path = Path(__file__).with_name("erdos1052-small-sole-core.py")
    spec = spec_from_file_location("small_sole_core", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.could_be_prime, cache(module.factor_counts)


could_be_prime, factor_counts = load_helpers()
MAX_BASE = 1500
MAX_TERMINALS = 6
MAX_HORIZON = 10**15
MAX_A = 64


def forced_closure(core, partial_seed=1):
    remaining = Counter(dict(core))
    simple = set()
    width = 0
    frontier = [partial_seed, *(p**e + 1 for p, e in core)]
    while frontier:
        factors = factor_counts(frontier.pop())
        width += factors.get(2, 0)
        for p, multiplicity in factors.items():
            if p == 2:
                continue
            if p in remaining:
                remaining[p] -= multiplicity
                if remaining[p] < 0:
                    return None
            elif multiplicity > 1 or p in simple:
                return None
            else:
                simple.add(p)
                frontier.append(p + 1)
    terminals = sum(not any(q in simple for q in factor_counts(p + 1)) for p in simple)
    return simple, tuple(remaining[p] for p, _ in core), width, terminals


def next_vertices(unavailable, last, roots, remaining, odd_parts, terminal_count, terminal_cap, horizon):
    for size in range(len(roots) + 1):
        if size == 0 and terminal_count == terminal_cap:
            continue
        for children in combinations(roots, size):
            children_product = prod(children)
            for charge, repeated_part in odd_parts:
                if any(used > budget for used, budget in zip(charge, remaining)):
                    continue
                odd_part = children_product * repeated_part
                if 2 * odd_part > horizon + 1:
                    continue
                twos = max(1, ((last + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    p = successor - 1
                    if p not in unavailable and could_be_prime(p):
                        yield p, children, charge
                    successor *= 2


def abundance_bound(core, closure):
    simple, remaining, _, terminals = closure
    abundance = prod(Fraction(p**e + 1, p**e) for p, e in core)
    abundance *= prod(Fraction(p + 1, p) for p in simple)
    if abundance >= 2 or terminals > MAX_TERMINALS:
        return None

    terminal_cap = MAX_TERMINALS - terminals
    unavailable = simple | {p for p, _ in core}
    odd_parts = [
        (charge, prod(p**used for (p, _), used in zip(core, charge)))
        for charge in product(*(range(budget + 1) for budget in remaining))
    ]
    stack = [(abundance, 2, (), remaining, 0)]
    upper = Fraction(0)
    visited = greatest_horizon = 0
    while stack:
        weight, last, roots, debt, terminal_count = stack.pop()
        visited += 1
        path_count = len(roots) + terminal_cap - terminal_count
        if path_count == 0:
            upper = max(upper, weight)
            continue
        cost = 2 * path_count
        # If the next prime exceeds the horizon, the log tail is at most cost/horizon.
        horizon = int(2 * cost / (1 - weight / 2)) + 1
        assert horizon <= MAX_HORIZON, (core, last, horizon)
        greatest_horizon = max(greatest_horizon, horizon)
        upper = max(upper, weight / (1 - Fraction(cost, horizon)))
        for p, children, charge in next_vertices(
            unavailable, last, roots, debt, odd_parts, terminal_count, terminal_cap, horizon
        ):
            new_weight = weight * Fraction(p + 1, p)
            if new_weight >= 2:
                continue
            new_roots = tuple(q for q in roots if q not in children) + (p,)
            new_debt = tuple(budget - used for budget, used in zip(debt, charge))
            stack.append((new_weight, p, new_roots, new_debt, terminal_count + (not children)))

    ratio = upper / (2 - upper)
    max_a = (ratio.numerator // ratio.denominator).bit_length() - 1
    assert max_a <= MAX_A, (core, max_a)
    return max_a, visited, greatest_horizon


def verify():
    primes = tuple(
        p for p in range(3, MAX_BASE + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    )
    counts = Counter()
    visited = maximum_horizon = maximum_a = seed_checks = 0
    solutions = []
    for p, q in combinations(primes, 2):
        for e, f in product((2, 3, 4), repeat=2):
            core = ((p, e), (q, f))
            closure = forced_closure(core)
            if closure is None:
                counts["inconsistent closure"] += 1
                continue
            result = abundance_bound(core, closure)
            if result is None:
                counts["terminal count or abundance"] += 1
                continue
            counts["searched"] += 1
            max_a, states, horizon = result
            visited += states
            maximum_horizon = max(maximum_horizon, horizon)
            maximum_a = max(maximum_a, max_a)
            for a in range(max(1, closure[2] - 1), max_a + 1):
                seed_checks += 1
                full = forced_closure(core, 2**a + 1)
                if full is None:
                    continue
                simple, remaining, width, terminals = full
                if not any(remaining) and width == a + 1 and terminals <= MAX_TERMINALS:
                    n = 2**a * prod(p**e for p, e in core) * prod(simple)
                    assert (2**a + 1) * prod(p**e + 1 for p, e in core) * prod(p + 1 for p in simple) == 2 * n
                    solutions.append(n)
    assert sum(counts.values()) == 253827
    assert not solutions, solutions
    print(f"Checked {sum(counts.values())} cores: {dict(counts)}.")
    print(f"{visited} states, greatest horizon {maximum_horizon}, maximum a {maximum_a}.")
    print(f"Checked {seed_checks} complete seeds. No solutions in the box.")


if __name__ == "__main__":
    verify()
