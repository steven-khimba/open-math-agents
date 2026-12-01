"""Certify at least five repeated bases after the D=4033 prefix (73, 823)."""

from fractions import Fraction
from functools import cache
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 823)
FIXED_BASES = (37, 103, 109)
EXTRA_LIMIT = 10_000
FACTOR_LIMIT = 10**12


def abundance(value):
    return Fraction(value + 1, value)


def verify():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    could_be_prime = pure['could_be_prime']
    target, cost, reserved = residual['TARGET'], residual['COST'], residual['RESERVED']
    modulus = prod(reserved)
    first, last = PREFIX

    def allowed(value):
        return gcd(value * (value + 1), modulus) == 1

    def forest(bases, repeated_upper, removed=0):
        return residual['forest_interval'](
            tuple(sorted(bases)), target / repeated_upper, target, cost - 4 - removed, set(),
            lambda p: p > last and allowed(p) and could_be_prime(p), simple_prefix=PREFIX,
        )

    assert residual['TRANSFER'] == 37 * 109 and target == Fraction(4096, 4033) and cost == 12
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved == {3, 5, 7, 13}
    assert all(factor_counts(p) == {p: 1} and allowed(p) for p in PREFIX)
    assert factor_counts(first + 1) == {2: 1, 37: 1}
    assert factor_counts(last + 1) == {2: 3, 103: 1}
    assert first < 103 < last < 103**2
    assert sum(residual['twos'](p + 1) for p in PREFIX) == 4
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 19 < 31 < 43 < first
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert not allowed(41) and not allowed(1721441)

    # The exponent at 103 is a multiple of four. Valuations three and
    # four force two extra repeated bases apiece. At valuation two, the
    # fourth base must be one of the first two primes in the chain below.
    assert 103 % 13 == 12 and 103**2 % 5 == 4
    phase_factors = {
        4: (56_275_441,),
        8: (10_433, 607_097_709_857),
        16: (118_369, 34_102_582_049),
    }
    for exponent, factors in phase_factors.items():
        for p in factors:
            assert factor_counts(p) == {p: 1} and pow(103, exponent, p) == p - 1
    assert all(not allowed(p) for exponent in (8, 16) for p in phase_factors[exponent])

    parent, child = 56_275_441, 28_137_721
    assert factor_counts(parent + 1) == {2: 1, child: 1}
    for p, q in ((child, 67), (child, 209_983), (209_983, 17)):
        assert factor_counts(q) == {q: 1} and (p + 1) % q == 0
    # If both parent and child are simple, the child forces repeated 67.
    # Then 209983 is simple and forces a second extra repeated base, 17.
    assert 17 < 67 < first and min(parent, child) > EXTRA_LIMIT

    # For a large fourth base, remove its component, its simple suppliers
    # and their simple ancestors. Each removed simple is at least 2q-1.
    # The prefix uses four cost units and the repeats at least four more.
    assert max(*FIXED_BASES, 17, 19, 1601) < EXTRA_LIMIT
    large_upper = prod(abundance(p**e) for p, e in ((37, 16), (103, 4), (109, 32)))
    large_counts = []
    for removed in range(5):
        loss = abundance(EXTRA_LIMIT**2) * abundance(2 * EXTRA_LIMIT - 1)**removed
        checked, possible = forest(FIXED_BASES, large_upper * loss, removed)
        assert not possible, removed
        large_counts.append(checked)
    assert large_counts == [6, 5, 4, 2, 1]

    coarse_checked = 0
    survivors = {}
    for extra in primes_below(EXTRA_LIMIT):
        if extra in (2, *reserved, *PREFIX, *FIXED_BASES):
            continue
        minima = {
            37: 5 if extra == 19 else 8 if extra == 17 else 16,
            103: 32,
            109: 16 if extra == 1601 else 32,
            extra: 2,
        }
        for p, exponent in minima.items():
            while p**exponent <= last or not allowed(pow(p, exponent, modulus)):
                exponent += 1
            minima[p] = exponent
        checked, possible = forest(minima, prod(abundance(p**e) for p, e in minima.items()))
        coarse_checked += checked
        if possible:
            survivors[extra] = minima
    assert coarse_checked == 11_445
    assert {q: minima[q] for q, minima in survivors.items()} == {11: 4, 29: 2, 41: 2, 59: 2, 61: 2, 521: 2}

    # Repeated bases 37 and 103 cannot supply 109. The only other possible
    # return would be from 521 at e = 54 mod 108, forcing simple 135721.
    # Its successor forces a component at 79, absent from the prefix and
    # outside the repeated support for this case.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(p):
        return tuple(e for e in range(period) if pow(p, e, 109) == 108
                     and allowed(pow(p, e, modulus)))

    assert period == 108 and period % 4 == 0 and 54 % 4 == 2
    returns = {p: phases for p in (37, 103, *survivors) if (phases := return_phases(p))}
    assert returns == {521: (54,)}
    assert factor_counts(521**2 + 1) == {2: 1, 135721: 1}
    assert factor_counts(135722) == {2: 1, 79: 1, 859: 1} and first < 79 < last
    assert all((p + 1) % 109 for p in PREFIX)
    assert all(minima[109] >= 32 for minima in survivors.values())

    @cache
    def supported(value, bases):
        pending = [(p, e) for p, e in factor_counts(value + 1).items() if p != 2 and p not in bases]
        seen = set()
        while pending:
            p, exponent = pending.pop()
            if (exponent != 1 or p in seen or not allowed(p)
                    or (p <= last and p not in PREFIX) or residual['twos'](p + 1) > cost):
                return False
            seen.add(p)
            pending.extend((q, e) for q, e in factor_counts(p + 1).items() if q != 2 and q not in bases)
        return True

    # The binary seed supplies one copy of 109, so at most four further
    # simple vertices supply at least 31 copies. A supplier of at least
    # eight copies and its simple ancestors all have value at least horizon.
    horizon = 2 * 109**8 - 1
    refined_checked = 0
    for extra, minima in survivors.items():
        bases = frozenset(minima)
        for p, exponent in minima.items():
            value = p**exponent
            while value <= last or not allowed(value) or (value <= FACTOR_LIMIT and not supported(value, bases)):
                exponent += 1
                value *= p
            minima[p] = exponent
        upper = prod(abundance(p**e) for p, e in minima.items())
        for removed in range(1, 5):
            checked, possible = forest(bases, upper * abundance(horizon)**removed, removed)
            refined_checked += checked
            assert not possible, (extra, removed)
    assert refined_checked == 145
    print(f'(73, 823) requires five repeated bases ({sum(large_counts):,} large, {coarse_checked:,} coarse, '
          f'{refined_checked:,} refined forest states).')


if __name__ == '__main__':
    verify()
