"""Certify five repeated bases after (73, 967)."""

from argparse import ArgumentParser
from fractions import Fraction
from math import lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def verify(replay=False):
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    target = residual['TARGET']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    prefix = (73, 967)
    bases = (11, 37, 109)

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
                                          lambda p: p > 967 and not forbidden(p) and pure['could_be_prime'](p),
                                          simple_prefix=prefix)

    # The prefix forces 11 repeated, with component larger than 967.
    # Its two incoming copies from 967 leave room for additional supply.
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert residual['COST'] == 12 and 2**18 + 1 == 5 * 13 * 37 * 109
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(967) == {967: 1} and factor_counts(968) == {2: 3, 11: 2}
    assert 73 < 11**2 < 967
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert forbidden(11)
    factors(11, 2, 61)
    factors(11, 4, 7321)
    assert forbidden(7321) and 61 < 73
    assert 37 + 1 == 2 * 19
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 31 < 43 < 73
    factors(109, 4, 41, 1721441)
    assert forbidden(1721441)

    # Exactly four repeated bases give one unknown repeated base. If
    # it is large, remove its component, simple suppliers and ancestors.
    # Neither prefix prime supplies it, leaving at most four removals.
    cutoff = 10_000
    large_checked = 0
    for removed in range(5):
        loss = abundance(cutoff**2) * abundance(2 * cutoff - 1)**removed
        checked, possible = forest((), {11: 8, 37: 16, 109: 32}, loss, removed)
        large_checked += checked
        assert not possible, removed

    coarse_checked = 0
    survivors = {}
    for extra in primes_below(cutoff):
        if extra in (2, *reserved, *bases, *prefix):
            continue
        # Exponent three at 37 requires 31 and 43 even if the extra
        # base is 19. At 109, valuations two and three require two
        # new bases each, leaving only 1601 as a low-phase exception.
        minima = {11: 4 if extra == 7321 else 6 if extra == 61 else 8,
                  37: 5 if extra == 19 else 8 if extra == 17 else 16,
                  109: 16 if extra == 1601 else 32, extra: 2}
        for p, e in minima.items():
            while p**e <= 967 or forbidden(pow(p, e, modulus)):
                e += 1
            minima[p] = e
        checked, possible = forest((extra,), minima, Fraction(1), 0)
        coarse_checked += checked
        if possible:
            survivors[extra] = minima
    assert set(survivors) == {41, 59, 61, 67, 71, 79, 89, 101, 191, 251, 311, 2029, 2089, 7321}

    # Direct repeated returns to 109 would need valuation one at the
    # indicated extra base. Its forced successor chain then reaches a
    # reserved prime or a prime absent below the least component.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(p):
        return tuple(e for e in range(period) if pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus)))

    assert not return_phases(11) and not return_phases(37)
    returners = {p for p in survivors if return_phases(p)}
    assert returners == {79, 101, 251, 2029, 2089}
    assert all(e % 4 == 2 for p in returners for e in return_phases(p))
    factors(79, 2, 3121)
    factors(101, 2, 5101)
    chain(5101, 2551, 29)
    factors(251, 2, 17)
    factors(2029, 2, 55633)
    chain(55633, 27817)
    factors(2089, 2, 3301)
    assert all(forbidden(p) for p in (3121, 27817, 3301)) and 17 < 29 < 73

    # Additional low exponent phases at the seven extra bases below.
    assert all(forbidden(p) for p in (41, 59, 71, 79, 191, 2029))
    factors(41, 2, 29)
    factors(59, 2, 1741)
    factors(59, 4, 17)
    factors(61, 2, 1861)
    factors(61, 4, 6922921)
    chain(6922921, 93553, 29)
    factors(71, 2, 2521)
    factors(71, 4, 12705841)
    chain(12705841, 50023)
    factors(79, 4, 41)
    factors(191, 2, 17)
    factors(191, 4, 41)
    factors(2029, 4, 94849)
    assert forbidden(61**3) and all(forbidden(p) for p in (1741, 1861, 2521, 50023, 94849))
    tightened = {41: 4, 59: 8, 61: 5, 71: 8, 79: 8, 191: 8, 2029: 8}

    # The binary seed supplies one copy. At least 31 further copies of
    # 109 come from at most four simple vertices beyond the fixed
    # terminals. Delete one with valuation at least eight and its
    # simple ancestors, all of value at least horizon.
    assert 74 % 109 and 968 % 109 and all(m[109] >= 32 for m in survivors.values())
    horizon = 2 * 109**8 - 1
    refined_checked = 0
    for extra, minima in survivors.items():
        minima[extra] = max(minima[extra], tightened.get(extra, 2))
        for removed in range(1, 5):
            loss = abundance(horizon)**removed
            checked, possible = forest((extra,), minima, loss, removed)
            refined_checked += checked
            assert not possible, (extra, removed)
    print(f'(73, 967) requires five repeated bases ({large_checked:,} large, {coarse_checked:,} coarse, '
          f'{refined_checked:,} refined forest states).', flush=True)

    if replay:
        prefixes = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
        prefixes['verify_strong_connectivity'](residual)
        assert not prefixes['verify_prefixes']([prefix], residual, primes_below, factor_counts, 1_500_000,
                                               require_strong=True, minimum_repeated=5,
                                               segment_limit=350_000_000, factor_limit=5_000_000_000_000)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true', help='Run the exact segmented exclusion as well.')
    verify(replay=parser.parse_args().replay)
