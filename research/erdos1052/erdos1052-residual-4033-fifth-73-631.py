"""Certify at least five repeated bases after the D=4033 prefix (73, 631)."""

from fractions import Fraction
from functools import cache
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 631)
FIXED_BASES = (37, 109, 79)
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
    target, cost = residual['TARGET'], residual['COST']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    last = PREFIX[-1]

    def allowed(value):
        return gcd(value * (value + 1), modulus) == 1

    def forest(bases, repeated_upper, removed=0):
        return residual['forest_interval'](
            tuple(sorted(bases)), target / repeated_upper, target, cost - 4 - removed, set(),
            lambda p: p > last and allowed(p) and could_be_prime(p), simple_prefix=PREFIX,
        )

    assert residual['TRANSFER'] == 37 * 109 and cost == 12
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved == {3, 5, 7, 13}
    assert all(factor_counts(p) == {p: 1} and allowed(p) for p in PREFIX)
    assert factor_counts(74) == {2: 1, 37: 1} and factor_counts(632) == {2: 3, 79: 1}
    assert 73 < 79 < last < 79**2
    assert sum(residual['twos'](p + 1) for p in PREFIX) == 4
    # Every residual component is 1 mod 3 and the target is 1 mod 3.
    # Its component count is even, but the forest overestimate allows both parities.
    assert 3 in reserved and target.numerator % 3 == target.denominator % 3 == 1

    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 19 < 31 < 43 < PREFIX[0]
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert not allowed(41) and not allowed(1721441)

    # Odd exponents at 79 supply 5. For even exponents, the successor
    # contains 79**(2**valuation) + 1. Valuations two and three each
    # force two extra bases, which do not fit in the one open slot.
    assert 79 % 5 == 4
    assert factor_counts(79**2 + 1) == {2: 1, 3121: 1} and (3121 + 1) % 7 == 0
    assert factor_counts(79**4 + 1) == {2: 1, 41: 1, 433: 1, 1097: 1}
    assert 41 < PREFIX[0] < 433 < last
    for p in (17, 97):
        assert factor_counts(p) == {p: 1} and pow(79, 8, p) == p - 1 and not allowed(p)
    high_exception = 1_021_793
    assert factor_counts(high_exception) == {high_exception: 1}
    assert pow(79, 16, high_exception) == high_exception - 1 and not allowed(high_exception)
    assert 3121 < EXTRA_LIMIT < high_exception

    # If the fourth repeated base is large, ignore its component and
    # delete every simple supplier of that base and its simple ancestors.
    # Neither prefix prime supplies it. At most four simple vertices can
    # be removed and each has value at least 2*EXTRA_LIMIT-1.
    assert max(17, 19, 1601, 3121) < EXTRA_LIMIT
    large_upper = prod(abundance(p**e) for p, e in ((37, 16), (109, 32), (79, 16)))
    large_counts = []
    for removed in range(5):
        loss = abundance(EXTRA_LIMIT**2) * abundance(2 * EXTRA_LIMIT - 1)**removed
        checked, possible = forest(FIXED_BASES, large_upper * loss, removed)
        assert not possible, removed
        large_counts.append(checked)
    assert large_counts == [5, 5, 4, 3, 1]

    coarse_checked = 0
    survivors = {}
    for extra in primes_below(EXTRA_LIMIT):
        if extra in (2, *reserved, *PREFIX, *FIXED_BASES):
            continue
        minima = {
            37: 5 if extra == 19 else 8 if extra == 17 else 16,
            109: 16 if extra == 1601 else 32,
            79: 2 if extra == 3121 else 32,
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
    assert coarse_checked == 8834
    assert {q: minima[q] for q, minima in survivors.items()} == {
        11: 4, 29: 2, 41: 2, 59: 2, 61: 2, 71: 2, 409: 2, 1609: 2, 2791: 2,
    }

    # The only potential repeated return to 109 is from 79 at valuation
    # one of its exponent. That phase forces a repeated 3121, now absent.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(p):
        return tuple(e for e in range(period) if pow(p, e, 109) == 108
                     and allowed(pow(p, e, modulus)))

    assert period == 108 and period % 4 == 0
    assert not return_phases(37) and not any(return_phases(q) for q in survivors)
    assert return_phases(79) == (54,) and 54 % 4 == 2 and 3121 not in survivors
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

    # At most four further simple vertices must supply at least 31 copies
    # of 109, since the binary seed supplies one. A supplier of at least
    # eight copies and its simple ancestors have value at least horizon.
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
    assert refined_checked == 216
    print(f'(73, 631) requires five repeated bases ({sum(large_counts):,} large, {coarse_checked:,} coarse, '
          f'{refined_checked:,} refined forest states).')


if __name__ == '__main__':
    verify()
