"""Replay modular constraints on the third terminal of a pure negative layer."""

from functools import cache
from itertools import combinations
from math import isqrt, lcm


PERIOD = 1260
MODULI = (3, 5, 7, 11, 13, 19, 29, 31, 37, 113, 127, 421)
ONES = (1,) * len(MODULI)
MINUS_TWOS = tuple((-2) % p for p in MODULI)


def admissible(residues):
    return all(r not in (0, p - 1) for r, p in zip(residues, MODULI))


@cache
def terminal(scale):
    # The terminal is 2**scale * x - 1 and x is 1 modulo each modulus.
    values = tuple((pow(2, scale, p) - 1) % p for p in MODULI)
    return values if admissible(values) else None


@cache
def advance(residues, cost):
    if cost % 2 == 0:
        return None
    values = tuple(
        (pow(2, cost, p) * r - 1) % p for r, p in zip(residues, MODULI)
    )
    return values if admissible(values) else None


def reachable(initial, first, last, scale_origin, third, trace_through=None):
    """Return all surviving states, optionally retaining their first steps."""
    states = {(1, initial, ())}
    for scale in range(first, last + 1):
        next_states = set()
        for debt, stems, trace in states:
            candidates = {}
            for stem, data in enumerate(stems):
                if data is None:
                    values = terminal((scale_origin + scale) % PERIOD) if scale == third else None
                else:
                    previous, residues = data
                    values = advance(residues, (scale - previous) % PERIOD)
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


def verify():
    for prime in MODULI:
        assert all(prime % d for d in range(2, isqrt(prime) + 1))
        assert pow(2, PERIOD, prime) == 1

    close = {}
    for gap in (2, 4, 6, 8):
        for second in range(1, PERIOD, 2):
            values = terminal(second)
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
        states = reachable(initial, -8, 40, third, 0, trace_through=3 if third == 1259 else None)
        if states:
            later[third] = len(states)
            if third == 1259:
                prefix = ((0,),) * 8 + ((2,), (2,), (1,), (1,))
                assert {trace for _, _, trace in states} == {prefix}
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
    primes = tuple(p for p in range(2, 1254)
                   if all(p % d for d in range(2, isqrt(p) + 1)))
    witnesses = tuple(p for p in primes if p > 2 and
                      all(pow(2, (p - 1) // q, p) != 1 for q in primes if (p - 1) % q == 0))
    assert 7 + max(witnesses) - 2 <= 1258
    period = lcm(PERIOD, *(p - 1 for p in witnesses))
    assert period % 3 == 0
    assert len(witnesses) == 78
    assert period.bit_length() == 268
    assert sum(period % p == 0 for p in primes if p > 2) == 41
    print('The remaining three-terminal phase has a 268-bit switch period '
          'with 41 distinct odd prime factors.')



if __name__ == '__main__':
    verify()
