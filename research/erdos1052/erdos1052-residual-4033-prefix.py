"""Replay exact bounded-prefix exclusions for the D=4033 residual."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv
from typing import NamedTuple


PREFIX_LIMIT = 100_000
FACTOR_LIMIT = 150_000_000
MINIMUM_EXPONENTS = {37: 3, 109: 4}


class Component(NamedTuple):
    value: int
    base: int
    exponent: int
    cost: int


def abundance(value):
    return Fraction(value + 1, value)


def verify_strong_connectivity(residual):
    """Exclude a proper source component in the residual successor graph."""
    transfer = residual["TRANSFER"]
    target = residual["TARGET"]
    reserved_product = prod(residual["RESERVED"])

    # A source component must contain both seed bases. If it contains only
    # 109, the abundance must be 110/109, forcing the lone power 109 itself.
    assert [int(seed * target) for seed in (1, 37, 109)] == [1, 37, 110]
    assert MINIMUM_EXPONENTS[109] > 1
    numerators = [numerator for numerator in range(transfer + 1, (transfer * target).numerator)
                  if numerator % 8 == 0 and gcd(numerator, reserved_product) == 1]
    assert numerators == [4048, 4064, 4072]

    seed_upper = prod(abundance(prime**exponent) for prime, exponent in MINIMUM_EXPONENTS.items())
    # At dyadic cost three, both seed powers and a 109 supplier use all slots.
    assert seed_upper * abundance(7411) < Fraction(4072, transfer)
    # At cost four, a supplier of cost >=2 also uses every remaining slot.
    inside = Fraction(4048, transfer)
    assert seed_upper * abundance(7411) < inside
    # For a cost-one supplier, bound the value of the sole fourth component.
    low = int(1 / (inside - 1)) + 1
    high = int(1 / (inside / (seed_upper * abundance(13297)) - 1))
    assert (low, high) == (269, 275)
    assert not any((value + 1) % 4 == 2 and gcd(value * (value + 1), reserved_product) == 1
                   for value in range(low, high + 1, 2))

    # At cost five, the least component cannot belong to either side.
    inside = Fraction(4064, transfer)
    assert max(inside, target / inside) < abundance(121)


def exact_small_count(target, count, required, last):
    numerator, denominator = target.numerator, target.denominator
    difference = numerator - denominator
    if count == 1:
        single, remainder = divmod(denominator, difference)
        if not remainder:
            yield single
        return

    prime, exponent = next(iter(required.items()))
    # (difference*w - denominator)(difference*other - denominator)
    # equals numerator*denominator. Both factors are positive integers.
    cap = (numerator * denominator + denominator) // difference
    power = prime**exponent
    while power <= cap:
        if power > last and difference * power > denominator:
            other, remainder = divmod(denominator * (power + 1), difference * power - denominator)
            if not remainder and other > last and power != other:
                yield min(power, other)
        power *= prime


def forced_choices(required, low, high):
    for prime, exponent in sorted(required.items()):
        power = prime**exponent
        while power < low:
            power *= prime
        while power <= high:
            yield power
            power *= prime


def smooth_choices(bases, low, high, width):
    """Enumerate possible successors for the sole optional base."""
    def walk(index, odd_part):
        if index == len(bases):
            for cost in range(1, width + 1):
                value = (odd_part << cost) - 1
                if value > high:
                    break
                if value >= low:
                    yield value
            return
        prime, cap = bases[index]
        exponent = 0
        while odd_part <= (high + 1) // 2 and (cap is None or exponent <= cap):
            yield from walk(index + 1, odd_part)
            odd_part *= prime
            exponent += 1

    yield from walk(0, 1)


def verify_prefixes(firsts, residual, primes_below, factor_counts, limit, prefix_length=None):
    avoids_reserved, twos = residual["avoids_reserved"], residual["twos"]
    target, cost = residual["TARGET"], residual["COST"]
    reserved_product = prod(residual["RESERVED"])

    def component(value, base, exponent):
        return Component(value, base, exponent, twos(value + 1))

    @cache
    def successors(atom):
        return factor_counts((atom.value + 1) >> atom.cost)

    initial_atoms = []
    for prime in primes_below(limit + 1):
        if prime in residual["RESERVED"]:
            continue
        exponent = MINIMUM_EXPONENTS.get(prime, 1)
        value = prime**exponent
        while value <= limit:
            if value > residual["SMALL_SIMPLE_LIMIT"] and avoids_reserved(value):
                initial_atoms.append(component(value, prime, exponent))
            value *= prime
            exponent += 1
    atoms = sorted(initial_atoms, key=lambda atom: atom.value)
    values = [atom.value for atom in atoms]
    by_value = {atom.value: atom for atom in atoms}

    @cache
    def admissible_large_atom(value):
        assert value <= FACTOR_LIMIT
        if not avoids_reserved(value):
            return None
        factorisation = factor_counts(value)
        if len(factorisation) != 1:
            return None
        base, exponent = next(iter(factorisation.items()))
        if base in residual["RESERVED"] or exponent < MINIMUM_EXPONENTS.get(base, 1):
            return None
        return component(value, base, exponent)

    @cache
    def least_power(prime, exponent, low):
        value = prime**exponent
        while value < low or not avoids_reserved(value):
            value *= prime
        return value

    def upper_abundance(required, occupied, count, low, repeats):
        upper = prod(abundance(least_power(p, exponent, low))
                     for p, exponent in required.items())
        remaining = count - len(required)
        # Allow every non-mandatory-seed base in required to be repeated.
        # This can weaken the upper bound when it is actually simple.
        extra_repeated = max(0, repeats - len(required.keys() - MINIMUM_EXPONENTS.keys()))
        if extra_repeated > remaining:
            return Fraction(0)
        positions = [remaining - extra_repeated, extra_repeated]
        for j in range(bisect_left(values, low), len(atoms)):
            atom = atoms[j]
            if atom.base in required or atom.base in occupied:
                continue
            if positions[0]:
                upper *= abundance(atom.value)
                positions[0] -= 1
            if positions[1] and atom.exponent > 1:
                upper *= abundance(atom.value)
                positions[1] -= 1
            if not any(positions):
                break
        # A value can be used in both relaxations above. An unlisted value
        # cannot have more abundance than a component at the cutoff.
        return upper * abundance(max(low, limit + 1))**sum(positions)

    def has_open_branch(first):
        visited = 0
        open_prefixes = []

        def visit(remaining, width, last, used, supplied, repeats):
            nonlocal visited
            visited += 1
            if remaining < 1:
                return False
            if remaining == 1:
                return width == 0 and repeats == 0 and len(used) % 2 == 0 and supplied == used

            # Modulo 3 the total residual component count is even.
            count = width - (len(used) + width) % 2
            required = {p: e for p, e in supplied.items() if p not in used}
            if len(required) > count or not count:
                return False
            for p, exponent in MINIMUM_EXPONENTS.items():
                if p not in used:
                    required[p] = max(required.get(p, 0), exponent)
            if len(required) > count:
                return False

            gap = remaining - 1
            low = max(last + 2, (gap.denominator + gap.numerator - 1) // gap.numerator)
            if upper_abundance(required, used, count, low, repeats) < remaining:
                return False
            high = int(count * remaining / gap)
            if high > 2 * low and len(required) >= count - 2:
                # The upper abundance decreases as the least future value rises.
                lower_bound = low
                while lower_bound < high:
                    middle = (lower_bound + high + 1) // 2
                    if upper_abundance(required, used, count, middle, repeats) >= remaining:
                        lower_bound = middle
                    else:
                        high = middle - 1

            if count == 1 or (count == 2 and required):
                candidates = set(exact_small_count(remaining, count, required, last))
            elif len(required) >= count - 1:
                candidates = set(forced_choices(required, low, high))
                if len(required) == count - 1:
                    bases = [(p, None) for p in required]
                    bases += [(p, e - supplied.get(p, 0)) for p, e in used.items()
                              if e > supplied.get(p, 0)]
                    candidates.update(smooth_choices(sorted(bases), low, high, width - len(required)))
            else:
                if upper_abundance(required, used, count, max(low, limit + 1), repeats) >= remaining:
                    return True
                start = bisect_left(values, low)
                end = bisect_right(values, min(high, limit))
                candidates = values[start:end]

            for value in sorted(candidates):
                if not low <= value <= high:
                    continue
                if value > FACTOR_LIMIT:
                    if gcd(value * (value + 1), reserved_product) == 1:
                        return True
                    continue
                atom = by_value.get(value) if value <= limit else admissible_large_atom(value)
                if atom is None or atom.cost > width or atom.base in used:
                    continue
                if atom.exponent < required.get(atom.base, 1):
                    continue
                incoming = supplied.copy()
                for p, exponent in successors(atom).items():
                    incoming[p] = supplied.get(p, 0) + exponent
                enlarged = used | {atom.base: atom.exponent}
                if any(incoming.get(p, 0) > exponent for p, exponent in enlarged.items()):
                    continue
                new_repeat = atom.base not in MINIMUM_EXPONENTS and atom.exponent > 1
                if visit(remaining / abundance(value), width - atom.cost, value, enlarged, incoming,
                         max(0, repeats - new_repeat)):
                    if prefix_length is None or len(used) >= prefix_length:
                        return True
                    assert len(used) == prefix_length - 1, f"Unenumerated prefix after {first}"
                    open_prefixes.append(tuple(p**e for p, e in used.items()) + (value,))
            return False

        first_atom = by_value[first]
        supplied = {p: 1 for p in MINIMUM_EXPONENTS}
        for p, exponent in successors(first_atom).items():
            supplied[p] = supplied.get(p, 0) + exponent
        possible = visit(target / abundance(first), cost - first_atom.cost, first,
                         {first_atom.base: first_atom.exponent}, supplied, 2 - (first_atom.exponent > 1))
        if prefix_length is not None:
            assert not possible, f"Unenumerated prefix after {first}"
        return possible or bool(open_prefixes), visited, tuple(open_prefixes)

    survivors = {}
    for first in firsts:
        possible, visits, open_prefixes = has_open_branch(first)
        print(f"{first}: {'open' if possible else 'excluded'} ({visits:,} prefix states).")
        if possible:
            survivors[first] = open_prefixes
    return survivors


def main():
    directory = Path(__file__).parent
    residual = run_path(str(directory / "erdos1052-residual-4033.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    prime_gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    factor_counts, primes_below = binary["factor_counts"], prime_gaps["primes_below"]
    # Recheck the assumptions needed by the prefix search without running
    # the independent three-repeated-base interval search.
    assert binary["binary_group"](18, residual["TRANSFER"], set()) == residual["RESERVED"]
    residual["verify_mandatory_exponents"]()
    firsts = residual["check_least_component"](primes_below, factor_counts)
    survivors = verify_prefixes(firsts, residual, primes_below, factor_counts, PREFIX_LIMIT)
    assert tuple(survivors) == (67, 73, 121, 157)
    assert not verify_prefixes([157], residual, primes_below, factor_counts, 1_500_000)
    print("Least residual component lies in [67, 73, 121].")
    verify_strong_connectivity(residual)
    print("The residual successor graph must be strongly connected.")
    if argv[1:] == ["--second-components"]:
        prefixes = verify_prefixes([67, 73, 121], residual, primes_below, factor_counts, 1_500_000,
                                   prefix_length=2)
        seconds = {first: tuple(second for _, second in pairs) for first, pairs in prefixes.items()}
        assert seconds == {
            67: (1531, 1597, 1621, 1627, 1657, 1681, 1723, 1753, 1801, 1873, 1933, 2017, 2083,
                 2137, 2251, 2293, 2593, 2707, 2797, 2803),
            73: (541, 547, 577, 613, 631, 661, 673, 691, 733, 757, 787, 823, 841, 877, 967, 997,
                 1033, 1051, 1093, 1153, 1201, 1213, 1237, 1297, 1321, 1381, 1453, 1621, 1657, 1681),
            121: (157, 193, 241, 277),
        }
        for first, values in seconds.items():
            print(f"{first}: {len(values)} second components remain in {list(values)}.")
    elif argv[1:] == ["--third-after-121"]:
        triples = verify_prefixes([121], residual, primes_below, factor_counts, 1_500_000, prefix_length=3)
        pairs = tuple((second, third) for _, second, third in triples[121])
        assert pairs == (
            (157, 1093), (157, 1153), (157, 1201), (157, 1213), (157, 1237), (157, 1297),
            (157, 1321), (157, 1381), (157, 1453), (157, 1621), (157, 1657), (157, 1681),
            (157, 1753), (157, 1873), (193, 541), (193, 673), (241, 361), (241, 397),
            (241, 421), (241, 457), (241, 577), (241, 613), (241, 661), (277, 313), (277, 361),
        )
        print(f"121: {len(pairs)} second and third component pairs remain in {list(pairs)}.")


if __name__ == "__main__":
    main()
