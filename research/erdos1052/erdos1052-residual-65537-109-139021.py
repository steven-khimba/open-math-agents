"""Restrict a continuation after 109,157,139021 using two q-receiving slots."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157, 139021)
TRANSFER = 65537
SPENT = {3, 5, 7, 13}
RETURNS = set(PREFIX) - SPENT


def abundance(value):
    return Fraction(value + 1, value)


def minimum_power(base, minimum):
    power = base
    while power < minimum:
        power *= base
    return power


def eligible(value):
    return value % 12 == 1 and gcd(value * (value + 1), 5 * 7 * 13) == 1


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor, twos = binary['factor_counts'], binary['twos']
    q = TRANSFER
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    incoming = Counter({q: 1})
    for p in PREFIX:
        assert factor(p) == {p: 1}
        incoming.update(factor(p + 1))
    del incoming[2]
    assert incoming == {q: 1, 3: 1, 5: 1, 7: 1, 13: 1, 11: 1, 79: 1, 5347: 1}
    assert fermat['remaining_count_parity'](target, {3: 1}, incoming) == 1
    assert 17 - sum(twos(p + 1) for p in PREFIX) == 7
    assert target == Fraction(304520495744, 304520488591)
    assert low == 42_572_416
    assert (q % 3, q**2 % 5, 11 % 3, 79 % 5, 5347 % 7) == (2, 4, 2, 4, 6)

    initial = {q: 4, 11: 8, 79: 6, 5347: 4}
    known = initial.keys() | set(PREFIX)
    assert all(caps['transfer_phase'](p) in (None, 0, 1) for p in known - {q})
    for p, e in initial.items():
        assert p**(e - (4 if p == q else 2)) < low <= p**e
    # In a five-component tail the only optional base receives the
    # successor of 65537 and is 1 mod 8. This would give all five
    # components cost one and contradict the residual cost of seven.
    # In the seven-component tail, the four mandatory even powers
    # and every receiver of 65537 are neutral in the odd ratio mod 4.
    odd_target = target / (1 << 7)
    assert odd_target.numerator % 4 == 3 * odd_target.denominator % 4
    # Exactly one of the three optional components is therefore 5 mod 8.
    # It cannot receive 65537, leaving at most two q-receiving slots.

    large = fermat['verify_phase_two_factor'](factor)
    assert not {17, large} & known and 17 % 3 == 2 and 17**6 < low < 17**8
    phase_two = initial | {17: 8, large: 1}
    assert factor(79**6 + 1).keys() == {2, 3121, 3169, 12289}
    assert not {3121, 3169, 12289} & (known | {17, large})
    assert factor(11**8 + 1).keys() == {2, 17, 6304673}
    assert 6304673 not in known | {17, large} and 6304673 < low
    assert prod(abundance(p**e) for p, e in phase_two.items()) * abundance(6304673**2) < target
    phase_two.update({11: 10, 79: 8})
    cap = prod(abundance(p**e) for p, e in phase_two.items())
    high = floor(1 / (target / cap - 1))
    assert high == 42_904_684
    support = [(p, None) for p in phase_two] + [(p, 1) for p in RETURNS]
    assert not any(
        eligible(w) and w % 8 == 5
        for w in shared['smooth_choices'](sorted(support), low, high, 1)
    )

    for phase, extras in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(extras)) == 3 and not known.intersection(extras)
        assert all(factor(p) == {p: 1} and pow(q, 1 << phase, p) == p - 1 for p in extras)
    first, second = 4_365_089, 58_689_313
    quotient, remainder = divmod(q**16 + 1, 2 * first * second)
    assert not remainder and quotient > 1
    assert all(factor(p) == {p: 1} and p not in known for p in (first, second))
    assert gcd(quotient, 2 * first * second * prod(known)) == 1

    # At high phases a recipient of 65537 is 1 mod 64. Cases
    # requiring all three optional bases must include a 5 mod 8 base.
    assert all((p - 1) % 64 for p in known - {q})
    for p, e in ((11, 12), (11, 14), (79, 6), (79, 8), (79, 10), (5347, 4)):
        outside = factor(p**e + 1).keys() - known - {2}
        assert len(outside) > 3 or (len(outside) == 3 and all(r % 8 == 1 for r in outside))
    assert (5347**6 + 1) % 5 == 0
    assert factor(11**8 + 1).keys() - known - {2} == {17, 6304673}
    assert all(r % 8 == 1 and r % 64 != 1 for r in (17, 6304673))
    assert factor(11**10 + 1).keys() - known - {2} == {61, 212601841}
    assert all(r % 64 != 1 for r in (61, 212601841))
    floors = {q: 32, 11: 10, 79: 12, 5347: 8}
    q_successor = (q**32 + 1) // 2
    assert minimum_power(61, low) == 61**5 and 212601841 >= low
    cap = prod(abundance(p**e) for p, e in floors.items())
    assert cap * prod(map(abundance, (61**5, 212601841, q_successor))) < target
    floors[11] = 16
    base_cap = prod(abundance(p**e) for p, e in floors.items())

    for phase, forced, expected in (
        (5, 1409, 42_572_875),
        (9, 70657, 42_572_415),
        (12, 4513793, 42_572_415),
        (15, 3604481, 42_572_555),
        (17, 786433, 42_572_415),
    ):
        assert forced not in known and factor(forced) == {forced: 1}
        assert pow(q, 1 << phase, forced) == forced - 1
        assert pow(q, 1 << phase, forced**2) != forced**2 - 1
        # The quotient of the cyclotomic successor goes into one
        # other q-recipient, leaving only the optional 5 mod 8 atom.
        power = minimum_power(forced, low)
        while not eligible(power):
            power *= forced
        cap = base_cap * abundance(power) * abundance(q_successor // forced)
        assert target > cap
        high = floor(1 / (target / cap - 1))
        assert high == expected
        if high < low:
            continue
        for value, base in caps['candidate_powers'](low, high, gaps['primes_below']):
            if base in known | {forced} or value % 8 != 5 or not eligible(value):
                continue
            outside = factor(value + 1).keys() - known - {2, forced}
            assert len(outside) > 1 or (outside and caps['transfer_phase'](next(iter(outside))) != phase)

    floors[q] = 128
    huge = q**60
    assert (q**128 + 1) // 2 > huge**2
    print(f'{PREFIX}: phases 2–6, 9, 12, 15 and 17 at 65537 excluded. Mandatory exponent floors are {floors}.')
    return floors, huge


if __name__ == '__main__':
    verify()
