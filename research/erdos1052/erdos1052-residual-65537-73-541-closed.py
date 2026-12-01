"""Close the 73/541 branch through finite cyclotomic support tests."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541)
TRANSFER = 65537
MANDATORY = (37, 271)
SATURATED = {3, 7}
MORE_FACTORS = {
    8: (70569649, 73870129, 407692659264049),
    16: (4365089, 58689313, 38899171806337, 731762088686190817,
         7941317009635833532183463618657),
    32: (194843724289,),
    64: (6700417, 208289537),
    128: (14379237889,),
}
POCKLINGTON_FACTORS = {
    38899171806337: (33766642193,),
    407692659264049: (199113793,),
    731762088686190817: (29416339, 16693),
    7941317009635833532183463618657: (9787278161463437771131,),
    9787278161463437771131: (7350952105227791,),
    7350952105227791: (24307900219,),
}
WITNESS_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23)


def layer_indices(exponent):
    return [d for d in range(2, exponent + 1, 2)
            if exponent % d == 0 and exponent // d % 2]


def extract_factors(value, primes):
    factors = {}
    for prime in primes:
        while value % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            value //= prime
    return factors, value


def possible_prime(value):
    """False requires an explicit Fermat witness."""
    return all(pow(base, value - 1, value) == 1
               for base in WITNESS_BASES if base < value)


def integer_root(value, exponent):
    estimate = 1 << ((value.bit_length() + exponent - 1) // exponent)
    while True:
        smaller = ((exponent - 1) * estimate + value // estimate**(exponent - 1)) // exponent
        if smaller >= estimate:
            return estimate
        estimate = smaller


def merge_blocks(parts):
    factors = {}
    remaining = []
    for named, cofactor in parts:
        for prime, multiplicity in named.items():
            factors[prime] = factors.get(prime, 0) + multiplicity
        if cofactor > 1:
            remaining.append(cofactor)

    coprime = []
    for value in remaining:
        for prime in factors:
            while value % prime == 0:
                value //= prime
                factors[prime] += 1
        if value == 1:
            continue
        overlap = [part for part in coprime if gcd(part, value) > 1]
        for part in overlap:
            coprime.remove(part)
            value *= part
        coprime.append(value)
    return factors, tuple(coprime)


def least_component(base, exponent, low, phase=None):
    if phase is None:
        step = 1
    else:
        step = 2 << phase
        exponent += ((1 << phase) - exponent) % step
    value = base**exponent
    multiplier = base**step
    while value < low:
        value *= multiplier
    # The candidate base is coprime to 84. Its residue period divides six.
    assert gcd(base, 84) == 1
    for _ in range(6):
        if value % 12 == 1 and (value + 1) % 7:
            return Fraction(value + 1, value)
        value *= multiplier
    return None


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    band = run_path(str(directory / 'erdos1052-residual-65537-73-541-six.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    band['verify'](541)
    factor, primes_below = binary['factor_counts'], gaps['primes_below']

    target = Fraction(1 << 17, TRANSFER) / prod(Fraction(w + 1, w) for w in PREFIX)
    assert target == Fraction(657_163_520, 657_139_499)
    numerator, denominator = target.numerator, target.denominator
    difference = numerator - denominator
    low = (denominator + difference - 1) // difference
    assert low == 27357

    # Eight ordered atoms remain. For residual abundance A>1 with k
    # atoms remaining, the next is at most k A/(A-1). The difference
    # between the unreduced numerator and denominator is at least one.
    caps = [8 * numerator // (numerator - denominator)]
    for count in range(7, 0, -1):
        caps.append(count * numerator * prod(caps))
    penultimate_cap, cap = caps[-2:]
    assert TRANSFER**198 <= cap < TRANSFER**199
    assert 37**512 <= cap < 37**1024 and 271**256 <= cap < 271**512

    def phase_successor(base, phase):
        value = base**(1 << phase) + 1
        return value // (value & -value)

    @cache
    def primitive_base(value):
        """Under a one-prime support assumption, return its only possible base."""
        for exponent in (2, *primes_below(value.bit_length())):
            root = integer_root(value, exponent)
            if root**exponent == value:
                return primitive_base(root)
        return value

    def supporting_phases(base, phase_37, phase_271):
        if base == 37:
            return (phase_37,)
        if base == 271:
            return (phase_271,)
        phases = []
        phase = 0 if base % 12 == 1 else 1
        while base**(1 << phase) <= cap:
            phases.append(phase)
            phase += 1
        return phases

    def support_possible(incoming, cofactors, free, phase_37, phase_271):
        # Every cofactor requires an outside base. With one spare slot,
        # either a cofactor occupies it or it stays available as one
        # additional base shared by all required successors.
        core = (set(PREFIX) - SATURATED) | incoming.keys() | {TRANSFER}
        for split in (None, *range(len(cofactors))):
            if split is not None and not free:
                continue
            single_bases = {primitive_base(n) for index, n in enumerate(cofactors) if index != split}
            if any(not possible_prime(p) for p in single_bases):
                continue
            bases = core | single_bases
            outside = None
            slots = free - (split is not None)
            for base in incoming.keys() | single_bases:
                options = set()
                for phase in supporting_phases(base, phase_37, phase_271):
                    value = phase_successor(base, phase)
                    for existing in bases:
                        while value % existing == 0:
                            value //= existing
                    if split is not None:
                        while (divisor := gcd(value, cofactors[split])) != 1:
                            value //= divisor
                    if value == 1:
                        options.add(None)
                    elif slots:
                        candidate = primitive_base(value)
                        if possible_prime(candidate):
                            options.add(candidate)
                if None in options:
                    continue
                outside = options if outside is None else outside & options
                if not outside:
                    break
            else:
                return True
        return False

    # Decompose q^e+1 into its odd cyclotomic factors. Order tests
    # assign every tested small prime to the appropriate layer(s).
    layers = {}
    named = {}
    for d in range(2, 199, 2):
        numerator = (TRANSFER**d + 1) // 2
        divisor = prod(layers[k] for k in layer_indices(d) if k != d)
        layers[d], remainder = divmod(numerator, divisor)
        assert not remainder
        named[d] = {}
    # Preserve the unstripped layers until their recursive construction
    # is complete, then separate the explicitly certified large primes.
    @cache
    def certify_prime(prime):
        if prime not in POCKLINGTON_FACTORS:
            assert factor(prime) == {prime: 1}
            return
        divisors = POCKLINGTON_FACTORS[prime]
        for divisor in divisors:
            certify_prime(divisor)
        known_part = prod(divisors)
        assert (prime - 1) % known_part == 0 and known_part**2 > prime
        assert pow(2, prime - 1, prime) == 1
        assert all(gcd(pow(2, (prime - 1) // divisor, prime) - 1, prime) == 1
                   for divisor in divisors)

    for d, roots in MORE_FACTORS.items():
        for root in roots:
            certify_prime(root)
        named[d], layers[d] = extract_factors(layers[d], roots)
        assert set(named[d]) == set(roots)

    small_primes = primes_below(1_000_001)
    for prime in small_primes:
        value = 1
        for d in range(1, 199):
            value = value * TRANSFER % prime
            if value == prime - 1:
                if d % 2 == 0:
                    for index in range(d, 199, 2 * d):
                        extra, layers[index] = extract_factors(layers[index], (prime,))
                        named[index].update(extra)
                break
            if value == 1:
                break

    other = {
        (base, phase): extract_factors(phase_successor(base, phase), small_primes)
        for base, phases in ((37, range(10)), (271, range(1, 9)))
        for phase in phases
    }
    remaining_exponents = set()
    for exponent in range(2, 199, 2):
        parts = [(named[d], layers[d]) for d in layer_indices(exponent)]
        assert prod(prod(p**e for p, e in factors.items()) * n for factors, n in parts) == (
            TRANSFER**exponent + 1
        ) // 2
        for j, k in product(range(10), range(1, 9)):
            factors, cofactors = merge_blocks((*parts, other[37, j], other[271, k]))
            known = set(PREFIX) | set(MANDATORY) | factors.keys() | {TRANSFER}
            assert all(gcd(n, prod(known)) == 1 for n in cofactors)
            if any(e > 1 or p in SATURATED for p, e in factors.items() if p in PREFIX):
                continue
            if factors.get(TRANSFER, 0) >= exponent:
                continue
            incoming = {p: factors.get(p, 0) + 1 for p in MANDATORY}
            incoming.update({
                p: e for p, e in factors.items()
                if p not in set(PREFIX) | set(MANDATORY) | {TRANSFER}
            })
            free = 7 - len(incoming) - len(cofactors)
            if free < 0:
                continue
            extra = sum(not possible_prime(n) and primitive_base(n) == n for n in cofactors)
            if extra > free:
                continue
            if not free and TRANSFER**exponent > penultimate_cap and any(
                n > penultimate_cap for n in cofactors
            ):
                continue
            forced = [
                least_component(p, e, low, j if p == 37 else k if p == 271 else None)
                for p, e in incoming.items()
            ]
            if None in forced:
                continue
            # One cofactor may split between several slots. At least
            # one of those atoms is at least its (free+1)-st root.
            heavy = [max(low, integer_root(n, free + 1)) for n in cofactors]
            upper = Fraction(TRANSFER**exponent + 1, TRANSFER**exponent) * prod(forced)
            upper *= prod(Fraction(w + 1, w) for w in heavy)
            upper *= Fraction(low + 1, low)**free
            if upper < target:
                continue
            assert free <= 1
            if support_possible(incoming, cofactors, free, j, k):
                remaining_exponents.add(exponent)
    assert not remaining_exponents, remaining_exponents
    print(f'{PREFIX}: all 99 even exponents at {TRANSFER} are excluded.')


if __name__ == '__main__':
    verify()
