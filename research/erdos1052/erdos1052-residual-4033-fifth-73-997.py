"""Certify five repeated bases after (73, 997)."""

from fractions import Fraction
from math import lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def verify():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    target = residual['TARGET']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    prefix = (73, 997)
    bases = (37, 109, 499)

    def forbidden(value):
        return any((value + 1) % p == 0 for p in reserved)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def chain(*primes):
        for p, q in zip(primes, primes[1:]):
            assert factor_counts(q) == {q: 1} and (p + 1) % q == 0

    def forest(extras, minima, loss, removed):
        lower = target / (prod(abundance(p**e) for p, e in minima.items()) * loss)
        return residual['forest_interval']((*bases, *extras), lower, target, 8 - removed, set(),
                                          lambda p: p > 997 and not forbidden(p) and pure['could_be_prime'](p),
                                          simple_prefix=prefix)

    # The prefix forces 499 repeated. Its exponent valuations two and
    # three need two further repeated bases each, beyond the one available
    # with exactly four repeats. Odd exponents and valuation one are invalid.
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert residual['COST'] == 12 and 2**18 + 1 == 5 * 13 * 37 * 109
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(997) == {997: 1} and factor_counts(998) == {2: 1, 499: 1}
    assert 73 < 499 < 997 and forbidden(499) and forbidden(499**2)
    factors(499, 4, 401, 10457)
    factors(499, 8, 17, 593)
    assert all(forbidden(p) for p in (401, 10457, 17, 593))
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 31 < 43 < 73
    factors(109, 4, 41, 1721441)
    assert forbidden(1721441)

    # If the unknown repeated base is large, remove its component, its
    # simple suppliers and their simple ancestors. Neither prefix prime
    # supplies it, leaving at most six removable simple vertices.
    cutoff = 10_000
    large_checked = 0
    for removed in range(7):
        loss = abundance(cutoff**2) * abundance(2 * cutoff - 1)**removed
        checked, possible = forest((), {37: 16, 109: 32, 499: 16}, loss, removed)
        large_checked += checked
        assert not possible, removed

    coarse_checked = 0
    survivors = {}
    for extra in primes_below(cutoff):
        if extra in (2, *reserved, *bases, *prefix):
            continue
        # Exponent three at 37 would require 31 and 43 even if the
        # unknown base is 19. At 109, valuations two and three each need
        # two new bases, leaving 1601 as the only low-phase exception.
        minima = {37: 5 if extra == 19 else 8 if extra == 17 else 16,
                  109: 16 if extra == 1601 else 32, 499: 16, extra: 2}
        for p, e in minima.items():
            while p**e <= 997 or forbidden(pow(p, e, modulus)):
                e += 1
            minima[p] = e
        checked, possible = forest((extra,), minima, Fraction(1), 0)
        coarse_checked += checked
        if possible:
            survivors[extra] = minima
    assert set(survivors) == {11, 19, 41, 43, 59, 61, 89, 331, 439, 601, 1531, 2311}

    # The only modular returns by an unknown repeated base are at 331
    # and 601. The former needs an odd exponent, forcing 83. The latter
    # needs valuation one, forcing 313 and 577. These destinations below
    # 997 are absent from the known components and the repeated supports.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(p):
        return tuple(e for e in range(period) if pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus)))

    assert not return_phases(37) and not return_phases(499)
    assert {p for p in survivors if return_phases(p)} == {331, 601}
    assert all(e % 2 for e in return_phases(331)) and all(e % 4 == 2 for e in return_phases(601))
    factors(331, 1, 83)
    factors(601, 2, 313, 577)
    assert all(73 < p < 997 and p not in bases for p in (83, 313, 577))

    # Rule out additional low valuations for the surviving extra bases.
    assert all(forbidden(p) for p in (11, 19, 41, 59, 601))
    factors(11, 2, 61)
    factors(11, 4, 7321)
    factors(19, 2, 181)
    factors(19, 4, 17)
    factors(37, 5, 1824841)
    chain(1824841, 71)
    factors(41, 2, 29)
    factors(59, 2, 1741)
    factors(59, 4, 17)
    factors(61, 2, 1861)
    factors(61, 4, 6922921)
    chain(6922921, 93553, 29)
    factors(331, 2, 29)
    factors(331, 4, 17)
    factors(331, 8, 72673)
    factors(601, 4, 41)
    assert forbidden(61**3) and forbidden(37**6)
    assert all(forbidden(p) for p in (7321, 1741, 1861, 72673))
    assert 61 < 71 < 73 and 73 < 181 < 997 and 17 < 29 < 41 < 73
    tightened = {11: 8, 19: 8, 41: 4, 59: 8, 61: 5, 331: 16, 601: 8}

    # At least 31 further copies of 109 must come from at most six
    # simple vertices. Delete one with valuation at least six and its
    # simple ancestors, all of value at least horizon.
    assert 74 % 109 and 998 % 109 and all(m[109] >= 32 for m in survivors.values())
    horizon = 2 * 109**6 - 1
    refined_checked = 0
    for extra, minima in survivors.items():
        minima[extra] = max(minima[extra], tightened.get(extra, 2))
        if extra == 19:
            minima[37] = max(minima[37], 7)
        for removed in range(1, 7):
            loss = abundance(horizon)**removed
            checked, possible = forest((extra,), minima, loss, removed)
            refined_checked += checked
            assert not possible, (extra, removed)
    print(f'(73, 997) requires five repeated bases ({large_checked:,} large, {coarse_checked:,} coarse, '
          f'{refined_checked:,} refined forest states).', flush=True)


if __name__ == '__main__':
    verify()
