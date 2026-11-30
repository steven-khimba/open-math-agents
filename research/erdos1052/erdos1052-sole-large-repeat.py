"""Exclude a sole repeated odd base above 2,000 when a >= 14."""

import importlib.util
from fractions import Fraction
from math import gcd
from pathlib import Path


UPPER_BASE = 750_000_000_000
# Additional Lucas certificates for the prime roots of the forcing paths.
LUCAS = {
    5704689200685129054721: (21, {2: 9, 3: 5, 5: 1, 12497: 1, 733803839347: 1}),
    733803839347: (2, {2: 1, 3: 1, 2203: 1, 55515497: 1}),
    93461639715357977769163558199606896584051237541638188580280321:
        (43, {2: 11, 3: 1, 5: 1, 7: 1, 13: 1, 31618624099079: 1,
              1057372046781162536274034354686893329625329: 1}),
    31618624099079: (17, {2: 1, 1789: 1, 10079: 1, 876769: 1}),
    1057372046781162536274034354686893329625329:
        (11, {2: 4, 3: 1, 8861: 1, 10608557: 1, 25353082741699: 1, 9243081088796207: 1}),
    25353082741699: (2, {2: 1, 3: 2, 16879: 1, 83447159: 1}),
    9243081088796207: (5, {2: 1, 20939: 1, 220714482277: 1}),
    220714482277: (5, {2: 2, 3: 2, 6130957841: 1}),
    116928085873074369829035993834596371340386703423373313:
        (5, {2: 16, 3: 3, 9959563: 1, 761145015334071629: 1, 8717008205877092841673: 1}),
    761145015334071629: (2, {2: 2, 13: 1, 1439: 1, 3463: 1, 2937316727: 1}),
    8717008205877092841673: (10, {2: 3, 3: 2, 188107: 1, 643620696810643: 1}),
    643620696810643: (2, {2: 1, 3: 2, 127: 1, 50153: 1, 5613799: 1}),
    31065037602817: (5, {2: 19, 3: 1, 7: 1, 2821517: 1}),
}
# Coprime divisors of the Fermat number, each 2 modulo 3.
BLOCKS = {
    9: (2424833, 7455602825647884208337395736200454918783366342657,
        741640062627530801524787141901937474059940781097519023905821316144415759504705008092818711693940737),
    11: (974849, 3560841906445833920513),
    12: (114689, 26017793, 63766529, 190274191361, 1256132134125569,
         568630647535356955169033410940867804839360742060818433),
    13: (2710954639361, 2663848877152141313, 319546020820551643220672513),
    15: (2327042503868417, 168768817029516972383024127016961),
    18: (13631489, 81274690703860512587777),
    19: (70525124609, 37590055514133754286524446080499713),
}
# A simple path would supply the terminal's forbidden small factor.
SMALL_CHILD_PATHS = {
    6: ((274177, 137089), 5),
    7: ((5704689200685129054721,), 7),
    10: ((6487031809,), 5),
    11: ((319489,), 5),
    15: ((1214251009,), 5),
    16: ((825753601,), 113),
    17: ((31065037602817,), 67),
}
# A simple path would supply a divisor of residue 2 outside the Fermat number.
DISJOINT_PATHS = {
    8: ((93461639715357977769163558199606896584051237541638188580280321,), 6813678835133),
    14: ((116928085873074369829035993834596371340386703423373313, 9661881871), 603867617),
}


def load_helper(name):
    path = Path(__file__).with_name(f"erdos1052-{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_base_bound(fifth, gap):
    cutoff = UPPER_BASE
    terminals = [p for p in fifth.MERSENNES if p <= cutoff]
    assert terminals == [3, 7, 31, 127, 8191, 131071, 524287, 2147483647]
    log_tail = (
        Fraction(2 * len(terminals), cutoff)
        + fifth.mersenne_tail(cutoff)
        + (2 + Fraction(4, cutoff)) / cutoff
        + Fraction(1, (cutoff + 1)**2)
    )
    assert gap.TARGET < Fraction(2**65, 2**64 + 1) * (1 - log_tail)


def exclude_remaining_base(r, forests, cutoff, fifth, abundance_for_width):

    def allowed(p):
        return p % 3 == 1 and (p + 1) % 5 != 0 and fifth.could_be_prime(p)

    def charged_tail(h):
        limit = 256 * h
        coefficient = 2 + Fraction(4, limit)
        tail = Fraction(0)
        odd_part = r
        while odd_part <= limit + 1:
            successor = odd_part << max(1, ((h + 1) // odd_part).bit_length())
            while successor <= limit + 1:
                p = successor - 1
                if allowed(p):
                    tail += Fraction(2, p - 1)
                successor *= 2
            tail += coefficient * Fraction(2, successor)
            odd_part *= r
        return tail + coefficient * Fraction(r, (r - 1) * odd_part)

    def next_vertices(roots, seen, horizon):
        for odd_part, children in fifth.bounded_subsets(roots, (horizon + 1) // 2):
            while 2 * odd_part <= horizon + 1:
                successor = odd_part << max(1, ((seen + 1) // odd_part).bit_length())
                while successor <= horizon + 1:
                    p = successor - 1
                    if allowed(p):
                        yield p, children, (successor & -successor).bit_length() - 1
                    successor *= 2
                odd_part *= r

    stack = []
    for _, weight, vertices in forests:
        assert {3, 5} <= vertices and any((p + 1) % 5 == 0 for p in vertices)
        roots = tuple(sorted(q for q in vertices if not any(
            p > q and (p + 1) % q == 0 for p in vertices
        )))
        width = sum(((p + 1) & -(p + 1)).bit_length() - 1 for p in vertices)
        stack.append((cutoff, weight, roots, width))

    visited = greatest_horizon = 0
    while stack:
        seen, weight, roots, width = stack.pop()
        target = abundance_for_width(width)
        visited += 1
        assert visited <= 100_000 and weight < target
        deficit = 1 - weight / target
        seen = max(seen, int(weight / (2 - weight)))
        horizon = seen
        while (Fraction(2 * len(roots), horizon)
               + fifth.mersenne_tail(horizon) + charged_tail(horizon)) >= deficit:
            horizon *= 2
            assert horizon < 2**120
        if horizon == seen:
            continue
        greatest_horizon = max(greatest_horizon, horizon)
        for p, children, twos in next_vertices(roots, seen, horizon):
            updated = tuple(sorted(set(roots).difference(children) | {p}))
            stack.append((p, weight * Fraction(p + 1, p), updated, width + twos))
    return visited, greatest_horizon


def fermat_candidates(lower, upper, minimum_s, is_prime):
    candidates = []
    for s in range(minimum_s, upper.bit_length()):
        step = 2**(s+2)
        for r in range(step + 1, upper + 1, step):
            if r <= lower or r % 3 != 2:
                continue
            if pow(2, 2**s, r) == r - 1 and is_prime(r):
                candidates.append((s, r))
    return candidates


def verify_middle_range(pure, seed, fifth):
    pure.CUTOFF = 2000
    pure.MAX_REPEATS = 1
    groups, terminals = pure.pure_trees()
    initial = list(pure.abundance_candidates(groups, len(terminals), 14, Fraction(1)))
    assert len(initial) == 22
    assert all({3, 5} <= vertices and any((p + 1) % 5 == 0 for p in vertices)
               for _, _, vertices in initial)

    matches = fermat_candidates(pure.CUTOFF, 100000, 2, seed.certified_prime)
    assert matches == [(4, 65537)]
    r = matches[0][1]
    forests = list(pure.abundance_candidates(groups, len(terminals), 16, Fraction(2, 3)))
    assert len(forests) == 20
    visible_roots = {q for _, _, vertices in forests for q in vertices
                     if not any(p > q and (p + 1) % q == 0 for p in vertices)}
    for v, p in ((1, 5), (2, 17), (3, 257)):
        assert p <= pure.CUTOFF and seed.certified_prime(p) and p not in visible_roots
        assert pow(r, 2**v, p) == p - 1

    repeated_ceiling = Fraction(r**16 + 1, r**16)

    def target(width):
        a = width + (16 - width) % 32
        return Fraction(2**(a + 1), 2**a + 1) / repeated_ceiling

    states, horizon = exclude_remaining_base(r, forests, pure.CUTOFF, fifth, target)
    assert (states, horizon) == (7070, 302245290172819882115068)
    print(f"Excluded base {r} in {states:,} states, horizon {horizon:,}.")


def verify():
    pure = load_helper("large-repeat-pure-forest")
    gap = load_helper("pure-forest-gap")
    fifth = load_helper("fifth-core")
    seed = load_helper("three-v11-seed")
    seed.LUCAS.update(LUCAS)
    check_base_bound(fifth, gap)

    groups, terminals = pure.pure_trees()
    initial = list(pure.abundance_candidates(groups, len(terminals), 14, Fraction(1)))
    assert all({3, 5} <= vertices and any((p + 1) % 5 == 0 for p in vertices)
               for _, _, vertices in initial)
    assert all(
        p <= pure.CUTOFF and seed.certified_prime(p) and (p + 1) % 3 == 0
        and pow(2, 2**level, p) == p - 1
        for level, p in ((2, 17), (3, 257), (4, 65537), (5, 641))
    )
    forests = list(pure.abundance_candidates(groups, len(terminals), 64, Fraction(2, 3)))
    visible_roots = {q for _, _, vertices in forests for q in vertices
                     if not any(p > q and (p + 1) % q == 0 for p in vertices)}

    counts = dict.fromkeys(range(6, 20), 1)
    for s, blocks in BLOCKS.items():
        product = 1
        for d in blocks:
            assert d % 3 == 2 and pow(2, 2**s, d) == d - 1 and gcd(d, product) == 1
            product *= d
        counts[s] = len(blocks)
    for s, (path, child) in SMALL_CHILD_PATHS.items():
        seed.check_path(2**(s-3), path)
        assert all(p > pure.CUTOFF and p % 3 == 1 for p in path)
        assert child <= pure.CUTOFF and child not in visible_roots and seed.certified_prime(child)
        assert (path[-1] + 1) % child == 0
        counts[s] += 1
    for s, (path, d) in DISJOINT_PATHS.items():
        seed.check_path(2**(s-3), path)
        assert all(p > pure.CUTOFF and p % 3 == 1 for p in path)
        assert d % 3 == 2 and (path[-1] + 1) % d == 0
        assert gcd(pow(2, 2**s, d) + 1, d) == 1
        counts[s] += 1
    assert min(counts.values()) == 2
    print("Repeated-base lower bounds by valuation from 6 to 19:", list(counts.values()))

    candidates = fermat_candidates(100000, UPPER_BASE, 20, seed.certified_prime)
    assert candidates == [(23, 167772161)]
    print("Only remaining valuation and base above 100,000:", candidates[0])

    r = candidates[0][1]
    minimum = Fraction(2**65, 2**64 + 1) * Fraction(r*r, r*r + 1)
    states, horizon = exclude_remaining_base(r, forests, pure.CUTOFF, fifth, lambda _: minimum)
    assert (states, horizon) == (343, 521532772288)
    print(f"Excluded base {r} in {states} states, horizon {horizon:,}.")

    verify_middle_range(pure, seed, fifth)


if __name__ == "__main__":
    verify()
