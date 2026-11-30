"""Bound the binary exponent when the sole repeated component is an odd power of 5."""

import importlib.util
from fractions import Fraction
from pathlib import Path


CUTOFF = 300
UPPER = Fraction(3, 2)
SEED_PRIMES = {
    3: 13, 11: 2113, 17: 137, 19: 229, 41: 10169, 43: 173, 59: 1181, 67: 269,
    73: 293, 89: 1069, 97: 389, 107: 857, 113: 58309, 137: 189061, 139: 557,
    163: 653, 193: 773, 227: 5449, 233: 30757, 251: 5021, 281: 3373,
}
SEED_BLOCKS = {83: 46202197673, 131: 269665073, 179: 31815461,
               211: 95110361, 241: 15594629, 257: 360197837}


def load_sole():
    path = Path(__file__).with_name("erdos1052-sole-repeat-list.py")
    spec = importlib.util.spec_from_file_location("sole", path)
    sole = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sole)
    return sole


def forest_bounds(sole, fifth):
    pure = sole.load_helper("large-repeat-pure-forest")
    pure.CUTOFF = CUTOFF
    groups, terminals = pure.pure_trees(5, eligible=lambda p: p % 3 == 1)
    assert terminals == [7, 19, 31, 79, 127, 199]
    terminal_tail, next_vertices = sole.tail_helpers(5, fifth)

    def path_cap(p):
        after = Fraction(2, 6*p - 2)
        for k in (2, 4):
            q = k*p - 1
            if q % 3 == 1 and fifth.could_be_prime(q):
                after = max(after, Fraction(2, q - 1))
        return min(Fraction(2, p - 1), Fraction(1, p) + after)

    def root_tail(roots, cutoff):
        limit = 4 * cutoff
        prices = dict.fromkeys(roots, Fraction(2, limit))
        for p, children, _ in next_vertices(roots, cutoff, limit, True):
            if children:
                cap = path_cap(p) / len(children)
                for q in children:
                    prices[q] = max(prices[q], cap)
        return sum(prices.values())

    return pure, groups, terminals, terminal_tail, next_vertices, root_tail


def low_cases(sole, fifth):
    pure, groups, terminals, terminal_tail, _, root_tail = forest_bounds(sole, fifth)
    repeated = Fraction(5**103 + 1, 5**103)
    tail = terminal_tail(CUTOFF, True)
    cases = []
    for _, weight, vertices, count in pure.forests(
        groups, (1 << len(terminals)) - 1, upper=UPPER
    ):
        # Prime 3 uses two factors of 2, and the repeated component uses one.
        width = max(14, 2 + sole.visible_width(vertices))
        a = min(width + (phase - width) % 16 for phase in (2, 6))
        target = UPPER * Fraction(2**a, 2**a + 1) / repeated
        if weight < target * (1 - tail - Fraction(2 * count, CUTOFF)):
            continue
        roots = frozenset(q for q in vertices if not any(
            p > q and (p + 1) % q == 0 for p in vertices
        ))
        if weight >= target * (1 - tail - root_tail(tuple(sorted(roots)), CUTOFF)):
            cases.append((weight, vertices, roots))
    return cases


def exclude_low_case(sole, fifth, case, minimum_a):
    _, _, _, terminal_tail, next_vertices, root_tail = forest_bounds(sole, fifth)
    repeated = Fraction(5**103 + 1, 5**103)
    weight, vertices, roots = case
    stack = [(CUTOFF, weight, tuple(sorted(roots)), 2 + sole.visible_width(vertices))]
    visited = furthest = 0
    while stack:
        seen, weight, roots, width = stack.pop()
        visited += 1
        width_floor = max(minimum_a, width)
        a = min(width_floor + (phase - width_floor) % 16 for phase in (2, 6))
        target = UPPER * Fraction(2**a, 2**a + 1) / repeated
        assert weight < target and visited <= 1000
        deficit = 1 - weight / target
        cutoff = max(seen, int(weight / (UPPER - weight)))
        if root_tail(roots, cutoff) + terminal_tail(cutoff, True) < deficit:
            continue

        horizon = 2 * cutoff
        while Fraction(2 * len(roots), horizon) + terminal_tail(horizon, True) >= deficit:
            horizon *= 2
            assert horizon < 2**127
        lo = cutoff
        for _ in range(2):
            mid = (lo + horizon) // 2
            if root_tail(roots, mid) + terminal_tail(mid, True) < deficit:
                horizon = mid
            else:
                lo = mid
        furthest = max(furthest, horizon)
        for p, children, twos in next_vertices(roots, cutoff, horizon, True):
            updated = tuple(sorted(set(roots).difference(children) | {p}))
            stack.append((p, weight * Fraction(p + 1, p), updated, width + twos))
    return visited, furthest


def verify():
    sole = load_sole()
    fifth = sole.load_helper("fifth-core")
    seed = sole.load_helper("three-v11-seed")
    cases = low_cases(sole, fifth)
    common = set.intersection(*(set(vertices) for _, vertices, _ in cases))
    assert common == {7, 13, 19, 31, 37, 61, 73, 79, 103, 127}
    assert len(cases) == 3
    roots = {available for _, _, available in cases}
    assert roots == {frozenset(qs) for qs in (
        (61, 73, 79, 103, 127, 199), (61, 73, 103, 127, 157), (61, 73, 103, 127, 157, 199)
    )}

    def obstructed(q):
        supplied, pending, frontier = {q}, [q], set()
        while pending:
            p = pending.pop()
            if p <= CUTOFF:
                frontier.add(p)
                continue
            if p % 3 == 2:
                return True
            for child, exponent in fifth.sole_core.factor_counts(p + 1).items():
                if child in (2, 5):
                    continue
                if exponent > 1 or child in supplied:
                    return True
                supplied.add(child)
                pending.append(child)
        return not any(frontier <= available for available in roots)

    assert seed.certified_prime(41) and 41 % 3 == 2 and (4**5 + 1) % 41 == 0
    for d, q in SEED_PRIMES.items():
        assert q != 5 and seed.certified_prime(q) and pow(2, 2*d, q) == q - 1
        assert obstructed(q), (d, q)
    for d, block in SEED_BLOCKS.items():
        assert block % 2 == 1 and block % 3 == 2 and block % 5 != 0
        assert pow(2, 2*d, block) == block - 1
    forbidden = SEED_PRIMES.keys() | SEED_BLOCKS.keys()
    least = next(d for d in range(3, 284, 2) if d % 8 in (1, 3)
                 and seed.certified_prime(d) and d not in forbidden)
    assert least == 283 and max(q for roots_set in roots for q in roots_set) == 199
    print("Three low forests survive when base 5 has odd repeated exponent.")
    print(f"The least remaining odd part of a is {least}, so a is at least {2*least}.")
    rejected = {
        tuple(sorted(vertices & {157, 199})): exclude_low_case(sole, fifth, (weight, vertices, available), 2*least)
        for weight, vertices, available in cases if not {157, 199} <= vertices
    }
    assert rejected == {(157,): (6, 547), (199,): (4, 525)}
    print("Only the low forest containing both 157 and 199 survives.")


if __name__ == "__main__":
    verify()
