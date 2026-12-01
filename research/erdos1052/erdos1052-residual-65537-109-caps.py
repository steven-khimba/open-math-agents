"""Exclude two high numerical prefixes in the 109 branch of transfer 65537."""

from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
COMMON = (3, 5, 7, 13, 109)
CASES = (
    (COMMON + (193, 841, 9340957), {11: (8, 10), 97: (4, 5), 421: (4, 5)},
     78_022_493, 78_978_108, 26_269),
    (COMMON + (241, 457, 33493), {11: (10, 12), 229: (4, 6), 16747: (4, 4)},
     533_418_123, 533_510_776, 2_298),
    (COMMON + (157, 139393, 30072613), {11: (8, 10), 79: (6, 8), 69697: (4, 5)},
     106_012_138, 106_447_218, 11_779),
    (COMMON + (157, 139981, 15258037), {11: (8, 10), 79: (6, 8), 69991: (2, 4)},
     137_343_539, 138_074_682, 19_488),
    (COMMON + (157, 140401, 11091757), {11: (10, 12), 79: (6, 8), 70201: (2, 4)},
     247_934_726, 247_954_353, 540),
    (COMMON + (157, 140617, 11108821), {11: (8, 10), 79: (6, 8), 70309: (2, 2)},
     66_170_628, 67_242_266, 29_724),
)


def abundance(value):
    return Fraction(value + 1, value)


def transfer_phase(prime):
    """If the order of 65537 at prime is a power >=2, return its log minus one."""
    residue = TRANSFER % prime
    order_twos = ((prime - 1) & -(prime - 1)).bit_length() - 1
    for phase in range(order_twos):
        if residue == prime - 1:
            return phase
        residue = residue * residue % prime
    return None


def high_phase_prime(prime):
    phase = transfer_phase(prime)
    return phase is not None and phase >= 5 and phase != 6


def candidate_powers(low, high, primes_below):
    """All odd prime powers of unit cost in the exact abundance band."""
    sieve = bytearray(b'\x01') * (high - low + 1)
    trial_primes = primes_below(isqrt(high) + 1)
    for p in (2, *trial_primes):
        first = -low % p
        sieve[first::p] = bytes((high - low - first) // p + 1)
    for value in range(low + (1 - low) % 4, high + 1, 4):
        if sieve[value - low]:
            yield value, value
    for p in trial_primes:
        power = p * p
        while power <= high:
            if power >= low and power % 4 == 1:
                yield power, p
            power *= p


def verify_case(prefix, exponent_pairs, low, high, count, factor, twos, primes_below):
    used = {}
    supplied = {TRANSFER: 1}
    for value in prefix:
        ((p, e),) = factor(value).items()
        assert p not in used
        used[p] = e
        for r, f in factor(value + 1).items():
            if r != 2:
                supplied[r] = supplied.get(r, 0) + f
    assert all(supplied.get(p, 0) <= e for p, e in used.items())
    saturated = {p for p, e in used.items() if supplied.get(p, 0) == e}
    assert {3, 5, 7} <= saturated
    assert supplied.keys() - used.keys() == exponent_pairs.keys() | {TRANSFER}
    assert 17 - sum(twos(w + 1) for w in prefix) == 6
    target = Fraction(1 << 17, TRANSFER) / prod(map(abundance, prefix))
    assert target.numerator % 3 == target.denominator % 3 != 0
    assert low == ceil(1 / (target - 1))
    known = supplied.keys() | used.keys()
    assert all(p < low for p in known)

    # There are four compulsory repeats. Saturated 3 and 5 force
    # the 65537 exponent to be divisible by four. None of the known
    # bases can receive a factor of the corresponding cyclotomic
    # successor, so at least one additional base is required.
    assert (TRANSFER % 3, TRANSFER % 5, TRANSFER**2 % 5) == (2, 2, 4)
    assert all(transfer_phase(p) in (None, 0, 1) for p in known - {TRANSFER})
    # Modulo 3 the future count is even, since all future components
    # are 1 modulo 3 and the target is 1 modulo 3. Thus exactly six
    # components remain, all with dyadic cost one.
    for phase, extras in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(extras)) == 3 and not set(extras) & known
        assert all(factor(p) == {p: 1} and pow(TRANSFER, 1 << phase, p) == p - 1 for p in extras)

    extras = (4_365_089, 58_689_313)
    assert all(factor(p) == {p: 1} and p not in known for p in extras)
    quotient, remainder = divmod(TRANSFER**16 + 1, 2 * prod(extras))
    assert not remainder and quotient > 1 and gcd(quotient, 2 * prod(extras) * prod(known)) == 1

    # At phase two the two optional bases must contain 17 and the
    # whole remaining quotient. No primality claim on the quotient
    # is needed, since a split would already use too many bases.
    phase_two_quotient, remainder = divmod(TRANSFER**4 + 1, 2 * 17)
    assert factor(17) == {17: 1} and 17 not in known and not remainder
    assert phase_two_quotient > 1 and gcd(phase_two_quotient, 2 * 17 * prod(known)) == 1
    assert 17 % 3 == 2 and 17**6 < low < 17**8
    floors = {}
    for p, (initial, raised) in exponent_pairs.items():
        exponent = supplied[p]
        while p**exponent < low or any((p**exponent + 1) % r == 0 for r in saturated):
            exponent += 1
        assert exponent == initial
        if raised > initial:
            outside = factor(p**initial + 1).keys() - known - {2}
            # At phase two this candidate needs an unavailable base.
            assert any(r != 17 and phase_two_quotient % r for r in outside)
            # In a high phase the cyclotomic successor of 65537
            # requires a slot distinct from at least two of these bases.
            assert sum(not high_phase_prime(r) for r in outside) >= 2
            for e in range(initial + 1, raised):
                assert any((p**e + 1) % r == 0 for r in saturated)
        floors[p] = p**raised
    phase_two = (*floors.values(), TRANSFER**4, 17**8, phase_two_quotient)
    assert prod(map(abundance, phase_two)) < target

    # At the remaining phases the odd cyclotomic product of 65537
    # lies entirely on at most two new bases. One component is at
    # least its square root, and the other lies in a tight band.
    huge = isqrt((TRANSFER**32 + 1) // 2)
    upper = prod(map(abundance, (*floors.values(), TRANSFER**32, huge)))
    assert target > upper and high == floor(1 / (target / upper - 1))
    assert low > isqrt(high)
    candidates = tuple(candidate_powers(low, high, primes_below))
    assert len(candidates) == count
    for value, p in candidates:
        if p in known or any((value + 1) % r == 0 for r in saturated):
            continue
        outside = factor(value + 1).keys() - known - {2}
        assert len(outside) > 1 or (outside and not high_phase_prime(next(iter(outside))))
    print(f'{prefix}: excluded after checking {count:,} prime powers.')


def verify():
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    for case in CASES:
        verify_case(*case, binary['factor_counts'], binary['twos'], gaps['primes_below'])


if __name__ == '__main__':
    verify()
