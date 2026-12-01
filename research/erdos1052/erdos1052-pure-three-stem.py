"""Replay modular constraints on the third terminal of a pure negative layer."""

from functools import cache
from itertools import combinations
from math import isqrt, lcm


PERIOD = 1260
MODULI = (3, 5, 7, 11, 13, 19, 29, 31, 37, 113, 127, 421)
ONES = (1,) * len(MODULI)
MINUS_TWOS = tuple((-2) % p for p in MODULI)


def admissible(residues, moduli):
    return all(r not in (0, p - 1) for r, p in zip(residues, moduli))


@cache
def terminal(scale, moduli):
    # The terminal is 2**scale * x - 1 and x is 1 modulo each modulus.
    values = tuple((pow(2, scale, p) - 1) % p for p in moduli)
    return values if admissible(values, moduli) else None


@cache
def advance(residues, cost, moduli):
    if cost % 2 == 0:
        return None
    values = tuple(
        (pow(2, cost, p) * r - 1) % p for r, p in zip(residues, moduli)
    )
    return values if admissible(values, moduli) else None


def reachable(initial, first, last, scale_origin, third, trace_through=None,
              *, moduli=MODULI, period=PERIOD):
    """Return all surviving states, optionally retaining their first steps."""
    states = {(1, initial, ())}
    for scale in range(first, last + 1):
        next_states = set()
        for debt, stems, trace in states:
            candidates = {}
            for stem, data in enumerate(stems):
                if data is None:
                    values = terminal((scale_origin + scale) % period, moduli) if scale == third else None
                else:
                    previous, residues = data
                    values = advance(residues, (scale - previous) % period, moduli)
                if values is not None:
                    candidates[stem] = values
            # debt = 2**scale * (1 - occupied weight through scale).
            # Before B, the three stems and 1 - 2**(-B) < alpha < 1
            # force this integer into {1, 2, 3} at every scale.
            minimum = max(0, 2 * debt - 3)
            maximum = min(len(candidates), 2 * debt - 1)
            for count in range(minimum, maximum + 1):
                for selected in combinations(candidates, count):
                    if scale == third and 2 not in selected:
                        continue
                    updated = list(stems)
                    for stem in selected:
                        updated[stem] = (scale, candidates[stem])
                    steps = trace + (selected,) if trace_through is not None and scale <= trace_through else trace
                    next_states.add((2 * debt - count, tuple(updated), steps))
        states = next_states
        if not states:
            break
    return states


def is_prime(number):
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def full_order_primes(primes, limit):
    def has_full_order(prime):
        remaining = prime - 1
        for q in primes:
            if q * q > remaining:
                break
            if remaining % q == 0:
                if pow(2, (prime - 1) // q, prime) == 1:
                    return False
                while remaining % q == 0:
                    remaining //= q
        return remaining == 1 or pow(2, (prime - 1) // remaining, prime) != 1

    return tuple(p for p in primes if 2 < p <= limit and has_full_order(p))



def verify():
    for prime in MODULI:
        assert is_prime(prime)
        assert pow(2, PERIOD, prime) == 1

    close = {}
    for gap in (2, 4, 6, 8):
        for second in range(1, PERIOD, 2):
            values = terminal(second, MODULI)
            if values is None:
                continue
            # At the first missing scale K, only the second
            # terminal appears and the compulsory stem has residue 1.
            initial = ((-1, ONES), (0, values), None)
            states = reachable(initial, 1, 56, second, gap, trace_through=3)
            if states:
                close[(gap, second)] = len(states)
                assert {trace for _, _, trace in states} == {((1,), (2,), (2,))}
    assert close == {(2, 1259): 7}
    print('Third-terminal gaps 2 through 8 leave only gap 2 and K = 1259 modulo 1260.')

    later = {}
    for third in range(1, PERIOD, 2):
        # At T-9 the currently active stem has residue 1 and the
        # idle stem last appeared at a multiple of the period.
        idle = -third
        if idle >= -9:
            idle -= PERIOD
        initial = ((-9, ONES), (idle, ONES), None)
        # In the surviving residue 1259, the first two stems do not
        # switch before the third appears. The third fills just two
        # scales, then the previously idle stem supplies a complete pair.
        states = reachable(initial, -8, 40, third, 0, trace_through=3 if third in (1, 1259) else None)
        if states:
            later[third] = len(states)
            if third == 1259:
                prefix = ((0,),) * 8 + ((2,), (2,), (1,), (1,))
                assert {trace for _, _, trace in states} == {prefix}
            elif third == 1:
                assert {trace for _, _, trace in states} == {
                    ((0,),) * 8 + ((2,),) * 4,
                    ((0,),) * 7 + ((),) + ((1, 2),) * 4,
                    ((0,),) * 6 + ((1,),) * 2 + ((2,),) * 4,
                }
    assert later == {1: 139, 1259: 7}
    print('Third-terminal gaps at least 10 require T = 1 or 1259 modulo 1260.')

    for scale in range(1, PERIOD, 2):
        idle = -scale
        if idle >= -1:
            idle -= PERIOD
        # The dormant stem at absolute phase -2 has residue 1. The
        # frozen stem at absolute phase 0 has residue -2. Look ahead
        # to check all possible continuations at this pair boundary.
        initial = ((-1, ONES), (idle - 2, ONES), (idle, MINUS_TWOS))
        states = reachable(initial, 0, 13, scale, None, trace_through=1)
        prefixes = {trace for _, _, trace in states}
        expected = {((0,), (0,))}
        if scale == 1259:
            expected.add(((1,), (1,)))
        assert prefixes == expected
    print('With a frozen stem at phase 0, an ordinary switch requires phase 1259.')

    # In the surviving phase T=1, K=1 as well, so T-K >= 1260.
    # Up through scale T-2, the first switch has a buffer of at least
    # 1258. The base buffer 7 and all these primitive orders fit.
    primes = tuple(p for p in range(2, 100_002) if is_prime(p))
    witnesses = full_order_primes(primes, 1253)
    assert 7 + max(witnesses) - 2 <= 1258
    period = lcm(PERIOD, *(p - 1 for p in witnesses))
    assert period % 3 == 0
    assert len(witnesses) == 78
    assert period.bit_length() == 268
    assert sum(period % p == 0 for p in primes if p > 2) == 41

    # Every earlier switch is at least 1260 scales before T. The
    # primitive-order lift therefore certifies both initial stems'
    # residues at the state T-9, including the idle scale's phase.
    phase = PERIOD
    for extra in ((67, 661, 4621), (53, 131, 547, 1171), (59, 349, 523, 1741, 2437)):
        assert all(is_prime(p) and period % (p - 1) == 0 for p in extra)
        local_period = lcm(PERIOD, *(p - 1 for p in extra))
        moduli = MODULI + extra
        ones = (1,) * len(moduli)
        possible = []
        for third in range(1, local_period, PERIOD):
            idle = -third
            if idle >= -9:
                idle -= local_period
            initial = ((-9, ones), (idle, ones), None)
            if reachable(initial, -8, 80, third, 0, moduli=moduli, period=local_period):
                possible.append(third)
        assert possible == [1]
        phase = lcm(phase, local_period)

    assert phase == 5_225_220 and period % phase == 0
    larger_witnesses = full_order_primes(primes, 100_001)
    assert 7 + max(larger_witnesses) - 2 <= phase - 2
    larger_period = lcm(PERIOD, *(p - 1 for p in larger_witnesses))
    assert len(larger_witnesses) == 3_603
    assert larger_period.bit_length() == 15_776
    assert sum(larger_period % p == 0 for p in primes if p > 2) == 1_269
    print('The remaining three-terminal phase has a 15,776-bit switch period '
          'with 1,269 distinct odd prime factors.')

    first_missing = next(p for p in primes if p > 2 and larger_period % p)
    assert first_missing == 1163
    double_run_witnesses = full_order_primes(primes, first_missing - 1)
    double_run_period = lcm(*(p - 1 for p in double_run_witnesses))
    assert len(double_run_witnesses) == 73
    assert double_run_period % phase == 0 and double_run_period.bit_length() == 244
    print('A vacancy before the third terminal forces a 244-bit divisor of its gap.')


if __name__ == '__main__':
    verify()
