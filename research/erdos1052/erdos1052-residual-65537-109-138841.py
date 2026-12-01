"""Restrict a continuation after 109,157,138841 to high exponent phases."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
PREFIX = (3, 5, 7, 13, 109, 157, 138841)


def abundance(value):
    return Fraction(value + 1, value)


def minimum_power(base, minimum):
    power = base
    while power < minimum:
        power *= base
    return power


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    factor, twos = binary['factor_counts'], binary['twos']
    q = TRANSFER
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    incoming = Counter({q: 1})
    for p in PREFIX:
        assert factor(p) == {p: 1}
        incoming.update(factor(p + 1))
    del incoming[2]
    spent = (3, 5, 7)
    assert incoming == {q: 1, 3: 1, 5: 1, 7: 1, 11: 2, 79: 1, 6311: 1}
    assert fermat['remaining_count_parity'](target, {3: 1}, incoming) == 1
    assert 17 - sum(twos(p + 1) for p in PREFIX) == 7
    assert low == 70_601_988
    assert (q % 3, 11 % 3, 79 % 5, 6311 % 3, q**2 % 5) == (2, 2, 4, 2, 4)

    # Each compulsory base repeats with even exponent. The 65537 exponent
    # is also divisible by four. None of the other known bases can divide
    # its successor, since an odd divisor has order divisible by eight.
    floors = {q: 4, 11: 8, 79: 6, 6311: 4}
    known = set(PREFIX) | floors.keys()
    assert all(caps['transfer_phase'](p) in (None, 0, 1) for p in known - {q})
    for p, e in floors.items():
        assert p**(e - (4 if p == q else 2)) < low <= p**e
    # With five atoms the only optional base receives the odd successor
    # of 65537. It is 1 mod 8, so all five atoms have cost one, contrary
    # to the residual cost of seven. Exactly seven atoms therefore remain.
    baseline = prod(abundance(p**e) for p, e in floors.items())

    large = fermat['verify_phase_two_factor'](factor)
    assert 17**6 < low < 17**8 and 17 % 3 == 2
    assert not {17, large} & known
    assert factor(79**6 + 1).keys() == {2, 3121, 3169, 12289}
    assert not {3121, 3169, 12289} & (known | {17, large})
    assert factor(11**8 + 1).keys() == {2, 17, 6304673}
    assert 6304673 not in known | {17, large} and 6304673 < low

    phase_two = baseline / abundance(79**6) * abundance(79**8) * abundance(17**8) * abundance(large)
    assert phase_two * abundance(6304673**2) < target
    phase_two = phase_two / abundance(11**8) * abundance(11**10)
    high = floor(1 / (target / phase_two - 1))
    assert high == 71_520_536
    returns = set(PREFIX) - set(spent)
    support = [(p, None) for p in floors.keys() | {17, large}] + [(p, 1) for p in returns]
    candidates = tuple(
        value for value in shared['smooth_choices'](sorted(support), low, high, 1)
        if value % 12 == 1 and gcd(value * (value + 1), 35) == 1
    )
    assert candidates == (71_184_541,)
    assert factor(candidates[0]) == {139: 1, 179: 1, 2861: 1}

    for phase, extras in (
        (3, (257, 311537, 70569649, 73870129)),
        (6, (641, 2689, 21377, 6700417)),
    ):
        assert len(set(extras)) == 4 and not known.intersection(extras)
        assert all(factor(p) == {p: 1} and pow(q, 1 << phase, p) == p - 1 for p in extras)
    first, second = 4_365_089, 58_689_313
    quotient, remainder = divmod(q**16 + 1, 2 * first * second)
    assert not remainder and quotient > 1
    assert gcd(quotient, 2 * first * second * prod(known)) == 1
    assert all(factor(p) == {p: 1} and p not in known and p < low for p in (first, second))
    assert baseline * prod(map(abundance, (first**2, second**2, quotient))) < target

    # All odd factors of the 65537 successor lie on the optional
    # bases and are 1 mod 64. Use each compulsory small-phase factor
    # to count occupied slots, then bound their abundance.
    assert all((p - 1) % 64 for p in known - {q})
    after_q = baseline / abundance(q**4) * abundance(q**32)
    q_successor = (q**32 + 1) // 2
    low_phase_bases = {
        (11, 1): (61,),
        (11, 2): (7321,),
        (11, 3): (17, 6304673),
        (79, 1): (3121,),
        (79, 2): (41, 433, 1097),
        (79, 3): (17, 97, 6481, 70978049),
        (6311, 1): (17, 277, 4229),
        (6311, 2): (41, 19345451420681),
        (6311, 3): (1553, 6762337),
    }
    for (p, phase), bases in low_phase_bases.items():
        assert not known.intersection(bases) and len(set(bases)) == len(bases)
        assert all(factor(r) == {r: 1} and pow(p, 1 << phase, r) == r - 1 for r in bases)
    for key in ((79, 2), (6311, 1)):
        assert len(low_phase_bases[key]) == 3 and all((p - 1) % 64 for p in low_phase_bases[key])
    assert len(low_phase_bases[79, 3]) == 4
    for bases in (
        low_phase_bases[11, 3], low_phase_bases[6311, 2], low_phase_bases[6311, 3],
        (61, 3121), (7321, 3121),
    ):
        assert len(set(bases)) == 2 and all((p - 1) % 64 for p in bases)
        maximum = after_q * abundance(q_successor) * prod(abundance(minimum_power(p, low)) for p in bases)
        assert maximum < target

    # A remaining small phase names exactly one low-order base. Both
    # of the other optional slots may receive factors from 65537, but
    # one must have size at least the square root of that odd successor.
    for forced, exponent, high, count in (
        (61, 5, 77_271_659, 184_161),
        (7321, 4, 70_603_577, 46),
        (3121, 4, 70_622_551, 577),
    ):
        for e in range(1, exponent):
            assert forced**e < low or any((forced**e + 1) % p == 0 for p in spent)
        raised = {11: 16, 79: 16, 6311: 16}
        if forced != 3121:
            raised[11] = 10 if forced == 61 else 12
        else:
            raised[79] = 6
        cap = prod(abundance(p**e) for p, e in raised.items())
        cap *= abundance(q**32) * abundance(forced**exponent) * abundance(isqrt(q_successor))
        assert target > cap and high == floor(1 / (target / cap - 1))
        tried = 0
        for value, base in caps['candidate_powers'](low, high, gaps['primes_below']):
            tried += 1
            if base in known | {forced} or any((value + 1) % p == 0 for p in spent):
                continue
            outside = factor(value + 1).keys() - known - {2, forced}
            assert len(outside) > 1 or (outside and not caps['high_phase_prime'](next(iter(outside))))
        assert tried == count
    floors = {p: 16 for p in (11, 79, 6311)} | {q: 32}
    base_cap = prod(abundance(p**e) for p, e in floors.items())
    phases = run_path(str(directory / 'erdos1052-residual-65537-109-phases.py'))
    counts = {5: (70_603_252, 39), 9: (low - 1, 0), 12: (low - 1, 0),
              15: (70_602_371, 10), 17: (low - 1, 0)}
    for phase, forced, _, _ in phases['CASES']:
        assert forced not in known and forced < low and factor(forced) == {forced: 1}
        assert pow(q, 1 << phase, forced) == forced - 1
        assert pow(q, 1 << phase, forced**2) != forced**2 - 1
        power = forced
        while power < low or power % 4 != 1 or any((power + 1) % p == 0 for p in spent):
            power *= forced
        # Removing the forced factor leaves a product on at most two
        # other bases. One of those components is at least this large.
        cap = base_cap * abundance(power) * abundance(isqrt(q_successor // forced))
        assert target > cap
        high = floor(1 / (target / cap - 1))
        expected, count = counts[phase]
        assert high == expected
        if high < low:
            assert count == 0
            continue
        candidates = tuple(caps['candidate_powers'](low, high, gaps['primes_below']))
        assert len(candidates) == count
        for value, base in candidates:
            if base in known | {forced} or any((value + 1) % p == 0 for p in spent):
                continue
            outside = factor(value + 1).keys() - known - {2, forced}
            assert len(outside) > 1 or (outside and caps['transfer_phase'](next(iter(outside))) != phase)

    floors[q] = 128
    huge = q**40
    assert (q**128 + 1) // 2 > huge**3
    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    assert maximum < 1 + Fraction(3, 10**17)
    assert floor(2 * target / (target - maximum)) == 141_203_977
    print(f'{PREFIX}: exponents at 11, 79 and 6311 are divisible by 16, and the 65537 exponent by 128.')
    repeat = run_path(str(directory / 'erdos1052-residual-65537-109-first-repeat.py'))
    tried, fits = repeat['check_repeated_first'](target, floors, huge, returns)
    assert (tried, fits) == (194, 124)
    print(f'{PREFIX}: the first optional atom must be simple ({tried} repeated candidates).')
    return floors, huge


if __name__ == '__main__':
    verify()
