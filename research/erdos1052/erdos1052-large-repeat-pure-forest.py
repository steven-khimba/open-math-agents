"""Enumerate the low simple forest and check its binary seed divisors."""

from collections import Counter
from fractions import Fraction
from math import isqrt


CUTOFF = 100_000
MAX_REPEATS = 35


def least_factors():
    factors = list(range(CUTOFF + 2))
    for p in range(2, isqrt(CUTOFF + 1) + 1):
        if factors[p] == p:
            for multiple in range(p * p, CUTOFF + 2, p):
                if factors[multiple] == multiple:
                    factors[multiple] = p
    return factors


def pure_trees(repeated=None, eligible=None):
    """Build visible simple trees with factors of the optional repeated base."""
    factors = least_factors()
    trees, groups, terminals = {}, {}, []
    for p in range(3, CUTOFF + 1, 2):
        if p == repeated or factors[p] != p or (eligible is not None and not eligible(p)):
            continue
        successor = p + 1
        numerator = successor & -successor
        odd_part = successor // numerator
        if repeated is not None:
            while odd_part % repeated == 0:
                odd_part //= repeated
                numerator *= repeated
        mask, vertices = 0, {p}
        if odd_part == 1:
            mask = 1 << len(terminals)
            terminals.append(p)

        while odd_part > 1:
            child = factors[odd_part]
            odd_part //= child
            if child not in trees or mask & trees[child][0]:
                break
            child_mask, child_numerator, child_vertices = trees[child]
            mask |= child_mask
            numerator *= child_numerator
            vertices.update(child_vertices)
        else:
            trees[p] = mask, numerator, vertices
            groups.setdefault(mask, []).append((Fraction(numerator, p), vertices))
    return groups, terminals


def forests(groups, available, weight=Fraction(1), used=0, vertices=frozenset(), roots=0, upper=2):
    if weight >= upper:
        return
    if not available:
        yield used, weight, vertices, roots
        return
    first = available & -available
    yield from forests(groups, available ^ first, weight, used, vertices, roots, upper)
    for mask, options in groups.items():
        if mask & first and not mask & ~available:
            for root_weight, root_vertices in options:
                yield from forests(
                    groups, available ^ mask, weight * root_weight, used | mask,
                    vertices | root_vertices, roots + 1, upper,
                )


def abundance_candidates(groups, terminal_count, minimum_a, charged_share):
    unseen_mersenne = 1 << (CUTOFF + 1).bit_length()
    log_tail_without_roots = (
        Fraction(MAX_REPEATS, CUTOFF * (CUTOFF + 1))
        + (2 + Fraction(4, CUTOFF)) * (
            Fraction(4, 3 * unseen_mersenne)
            + charged_share * (Fraction(CUTOFF + 1, CUTOFF) ** MAX_REPEATS - 1)
        )
    )
    target = Fraction(2 ** (minimum_a + 1), 2**minimum_a + 1)
    for mask, weight, vertices, roots in forests(groups, (1 << terminal_count) - 1):
        lower = target * (1 - log_tail_without_roots - Fraction(2 * roots, CUTOFF))
        if weight >= lower:
            yield mask, weight, vertices


def small_seed_obstructions(factors):
    by_valuation = {}
    for p in range(129, CUTOFF + 1, 128):
        if factors[p] != p:
            continue
        order = remaining = p - 1
        while remaining > 1:
            factor = factors[remaining]
            while order % factor == 0 and pow(2, order // factor, p) == 1:
                order //= factor
            while remaining % factor == 0:
                remaining //= factor
        even_part = order & -order
        if even_part >= 128:
            valuation = even_part.bit_length() - 2
            by_valuation.setdefault(valuation, set()).add(order // even_part)

    return {
        valuation: sorted(d for d in values if not any(d % k == 0 for k in values if k < d))
        for valuation, values in by_valuation.items()
    }


def verify():
    groups, terminals = pure_trees()
    assert terminals == [3, 7, 31, 127, 8191]
    initial = list(abundance_candidates(groups, len(terminals), 14, Fraction(1)))
    assert len(initial) == 38
    for _, _, vertices in initial:
        assert {3, 5, 7} <= vertices
        assert any((p + 1) % 5 == 0 for p in vertices)

    survivors = list(abundance_candidates(groups, len(terminals), 64, Fraction(2, 3)))
    counts = Counter(mask for mask, _, _ in survivors)
    common = frozenset.intersection(*(vertices for _, _, vertices in survivors))
    min_two_cost = min(weight.numerator.bit_length() - 1 for _, weight, _ in survivors)
    assert counts == {0b00111: 14, 0b10111: 19}
    assert common == {3, 5, 7, 19, 31, 223}
    assert min_two_cost == 23
    possible_seed_primes = {
        p for _, _, vertices in survivors for p in vertices if (p - 1) % 128 == 0
    }
    assert possible_seed_primes == {37633}
    assert (37633 - 1) % 256 == 0 and pow(2, (37633 - 1) // 4, 37633) == 1
    visible_roots = {
        p for _, _, vertices in survivors for p in vertices
        if all((q + 1) % p for q in vertices if q > p)
    }
    assert visible_roots == {
        19, 31, 223, 607, 991, 1783, 3967, 7927, 7933, 8191, 16381,
        19423, 37633, 37657, 63463, 63487,
    }
    factors = least_factors()
    for modulus, p in ((4, 17), (8, 257), (16, 65537), (32, 641)):
        assert p <= CUTOFF and factors[p] == p
        assert (p + 1) % 3 == 0 and pow(2, modulus, p) == p - 1
    for p in (274177, 137089):
        assert all(p % d for d in range(2, isqrt(p) + 1))
    assert pow(2, 64, 274177) == 274176
    assert 274177 + 1 == 2 * 137089 and (137089 + 1) % 5 == 0

    large_fermat_factor = 67280421310721
    assert 274177 * large_fermat_factor == 2**64 + 1
    assert all(large_fermat_factor % d for d in range(3, isqrt(large_fermat_factor) + 1, 2))
    assert (large_fermat_factor + 1) % 9 == 0
    forbidden_exponents = {
        large_fermat_factor: {0: 3, 1: 13, 2: 17, 4: 449, 6: 257},
        274177: {1: 5, 2: 2617},
        137089: {0: 5, 1: 109, 2: 313},
    }
    for base, witnesses in forbidden_exponents.items():
        for valuation, p in witnesses.items():
            assert p <= CUTOFF and factors[p] == p and p not in visible_roots
            assert pow(base, 2**valuation, p) == p - 1

    assert small_seed_obstructions(factors) == {
        6: [3, 13, 23, 31, 55, 59, 77, 119, 157, 181, 223, 235, 331],
        7: [7, 9, 15, 19, 23, 51, 71, 89, 101, 149],
        8: [13, 37, 41, 63, 75, 79, 85, 93],
        9: [5, 39],
        10: [3, 5],
    }
    print(f"{len(initial)} initial and {len(survivors)} refined forests.")
    print(f"Common simple primes: {sorted(common)}. No possible seed prime <= {CUTOFF}.")
    print(f"Minimum visible 2-adic cost: {min_two_cost}.")


if __name__ == "__main__":
    verify()
