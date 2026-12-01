"""Restrict a residual with direct transfer 65537 and binary exponent 16."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import lcm, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
WIDTH = 17
TARGET = Fraction(1 << WIDTH, TRANSFER)
SMALL_CUTOFF = 500
FACTOR_CUTOFF = 10**12


def verify_odd_exponent():
    """Exclude odd exponent at the mandatory repeated base 65537."""
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    prime_search = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    upper_abundance = binary['upper_abundance']
    primes = tuple(prime_search['primes_below'](SMALL_CUTOFF + 1))
    twos = binary['twos']
    assert 2**16 + 1 == TRANSFER and factor_counts(TRANSFER) == {TRANSFER: 1}
    assert binary['binary_group'](16, TRANSFER, set()) == set()

    unrestricted = lambda p: False
    assert upper_abundance(WIDTH, {TRANSFER: 2}, set(), {3}, lambda p: p % 3 == 2) < TARGET
    assert upper_abundance(WIDTH, {TRANSFER: 2, 3: 2}, set(), {5}, unrestricted) < TARGET
    assert upper_abundance(WIDTH, {TRANSFER: 2, 3: 2, 5: 2}, set(), set(), unrestricted) < TARGET
    # If e_65537 is odd, 65537 + 1 divides its successor and forces 3
    # to repeat. The preceding bounds give simple 5, which supplies
    # another unit at 3. Other factors of the 65537 successor are ignored.
    assert factor_counts(TRANSFER + 1) == {2: 1, 3: 2, 11: 1, 331: 1}
    assert factor_counts(5 + 1) == {2: 1, 3: 1}
    assert TRANSFER % 4 == 1

    def abundance(value):
        return Fraction(value + 1, value)

    def can_reach_target(fixed, incoming, higher):
        if any(incoming.get(p, 0) > exponent for p, exponent in fixed.items()):
            return False
        saturated = {p for p, exponent in fixed.items() if incoming.get(p, 0) == exponent}
        # Use cost one for unexpanded large powers and for the transfer base.
        used_cost = sum(twos(p**exponent + 1) for p, exponent in fixed.items()) + len(higher) + 1
        remaining = WIDTH - used_cost
        required = incoming.keys() - fixed.keys() - higher.keys()
        if len(required) > remaining:
            return False
        upper = abundance(TRANSFER**3)
        upper *= prod(abundance(p**exponent) for p, exponent in (fixed | higher).items())

        @cache
        def permitted_options(p, minimum):
            # Cost and the residue tests below depend only on this period.
            period = lcm(2, *(r - 1 for r in saturated if r != p))
            by_cost = {}
            for exponent in range(minimum, minimum + period):
                if any(pow(p, exponent, r) == r - 1 for r in saturated):
                    continue
                value = p**exponent
                by_cost.setdefault(twos(value + 1), abundance(value))
                if len(by_cost) == 2 or (by_cost and twos(p + 1) == 1):
                    break
            return by_cost

        weights = [Fraction(1)] + [Fraction(0)] * remaining
        for p in sorted(required | (set(primes) - fixed.keys() - higher.keys())):
            if p in required:
                options = permitted_options(p, incoming[p])
                updated = [Fraction(0)] * (remaining + 1)
            else:
                # The square is an upper allowance for every repeated
                # exponent, even if its own residues would be forbidden.
                options = {1: abundance(p**2)}
                if all(p % r != r - 1 for r in saturated):
                    options[twos(p + 1)] = abundance(p)
                updated = weights.copy()
            for cost, factor in options.items():
                for spent, weight in enumerate(weights[:max(0, remaining + 1 - cost)]):
                    updated[spent + cost] = max(updated[spent + cost], weight * factor)
            weights = updated
        filler = abundance(SMALL_CUTOFF)
        return upper * max(weight * filler**(remaining - spent)
                           for spent, weight in enumerate(weights)) >= TARGET

    visited = Counter()

    def replay(fixed, incoming, higher, depth=0):
        visited[depth] += 1
        if not can_reach_target(fixed, incoming, higher):
            return
        remaining = incoming.keys() - fixed.keys() - higher.keys()
        assert remaining, (fixed, incoming, higher)
        p = min(remaining)
        exponent = incoming[p]
        while p**exponent <= FACTOR_CUTOFF:
            successor_factors = Counter(factor_counts(p**exponent + 1))
            successor_factors.pop(2, None)
            successor_factors.pop(TRANSFER, None)
            replay(fixed | {p: exponent}, incoming + successor_factors, higher, depth + 1)
            exponent += 1
        replay(fixed, incoming, higher | {p: exponent}, depth + 1)

    replay({5: 1}, Counter({3: 3, 11: 1, 331: 1}), {})
    assert visited == {0: 1, 1: 24, 2: 12}
    print('Transfer 65537: odd repeated exponent excluded in 37 states.')


if __name__ == '__main__':
    verify_odd_exponent()
