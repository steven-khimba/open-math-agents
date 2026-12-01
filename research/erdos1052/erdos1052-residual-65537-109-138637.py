"""Exclude five-base continuations after 3, 5, 7, 13, 109, 157."""

from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


START = (3, 5, 7, 13, 109, 157)
PREFIX = (*START, 138637)
CASES = (
    (PREFIX, ((11, 10, 12), (79, 6, 8), (103, 6, 6), (673, 3, 4)),
     280_445_524, 280_920_693, 12_237),
    ((*START, 138793), ((11, 8, 10), (79, 6, 8), (29, 6, 8), (2393, 4, 6)),
     85_667_582, 85_966_242, 8_149),
    ((*START, 138937), ((11, 8, 10), (79, 6, 8), (127, 4, 6), (547, 4, 6)),
     52_245_229, 52_351_332, 2_953),
    ((*START, 139177), ((11, 8, 10), (79, 4, 6), (53, 8, 8), (101, 4, 6)),
     31_693_752, 31_737_634, 1_272),
)


def verify_case(prefix, exponent_floors, low, high, count, binary, primes_below, shared):
    q = shared['TRANSFER']
    abundance = shared['abundance']
    factor = binary['factor_counts']
    twos = binary['twos']
    supplied = {q: 1}
    for value in prefix:
        assert factor(value) == {value: 1}
        for p, exponent in factor(value + 1).items():
            if p != 2:
                supplied[p] = supplied.get(p, 0) + exponent
    assert supplied.keys() - set(prefix) == {q, *(p for p, _, _ in exponent_floors)}
    assert all(exponent == 1 for exponent in supplied.values())
    saturated = supplied.keys() & set(prefix)
    assert {3, 5, 7} <= saturated
    assert 17 - sum(twos(value + 1) for value in prefix) == 7
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    assert target.numerator % 3 == -(target.denominator % 3) % 3 != 0
    assert low == ceil(1 / (target - 1))
    known = supplied.keys() | set(prefix)
    assert all(p < low for p in known)

    # All five new compulsory bases repeat. Once 3 and 5 are fully
    # supplied, the exponent at 65537 is divisible by four. In any
    # such phase its cyclotomic successor needs an additional base.
    # The odd remaining count is therefore seven, with unit cost.
    assert (q % 3, q % 5, q**2 % 5) == (2, 2, 4)
    assert all(shared['transfer_phase'](p) in (None, 0, 1) for p in known - {q})

    # The two optional slots cannot hold the three distinct new
    # factors forced by either phase three or phase six at 65537.
    for phase, extras in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(extras)) == 3 and not set(extras) & known
        assert all(factor(p) == {p: 1} and pow(q, 1 << phase, p) == p - 1 for p in extras)
    extras = (4_365_089, 58_689_313)
    assert all(factor(p) == {p: 1} and p not in known for p in extras)
    quotient, remainder = divmod(q**16 + 1, 2 * prod(extras))
    assert not remainder and quotient > 1 and gcd(quotient, 2 * prod(extras) * prod(known)) == 1

    # Phase two assigns both optional bases through 17 and a quotient.
    # At phase five or higher at least one optional base has a high
    # order of 65537, independently of the valuation of its component.
    phase_two, remainder = divmod(q**4 + 1, 2 * 17)
    assert factor(17) == {17: 1} and 17 not in known and not remainder
    assert phase_two > 1 and gcd(phase_two, 2 * 17 * prod(known)) == 1
    assert 17 % 3 == 2 and 17**6 < low < 17**8
    floors = {}
    for p, initial, raised in exponent_floors:
        e = 2
        while p**e < low or p**e % 4 != 1 or any((p**e + 1) % r == 0 for r in saturated):
            e += 1
        assert e >= initial
        if initial < raised:
            outside = factor(p**initial + 1).keys() - known - {2}
            assert any(r != 17 and phase_two % r for r in outside)
            assert sum(not shared['high_phase_prime'](r) for r in outside) >= 2
            for e in range(initial + 1, raised):
                assert p**e % 4 != 1 or any((p**e + 1) % r == 0 for r in saturated)
        floors[p] = p**raised
    assert prod(map(abundance, (*floors.values(), q**4, 17**8, phase_two))) < target

    # In a late phase, one of the two new components is at least the
    # square root of the odd cyclotomic product. Screen the other
    # component against the exact abundance band and possible support.
    huge = isqrt((q**32 + 1) // 2)
    upper = prod(map(abundance, (*floors.values(), q**32, huge)))
    assert target > upper
    assert high == floor(1 / (target / upper - 1))
    candidates = tuple(shared['candidate_powers'](low, high, primes_below))
    assert len(candidates) == count
    for value, p in candidates:
        if p in known or any((value + 1) % r == 0 for r in saturated):
            continue
        outside = factor(value + 1).keys() - known - {2}
        assert len(outside) > 1 or (outside and not shared['high_phase_prime'](next(iter(outside))))
    print(f'{prefix}: excluded after checking {len(candidates):,} prime powers.')


def verify():
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    shared = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    for case in CASES:
        verify_case(*case, binary, gaps['primes_below'], shared)


if __name__ == '__main__':
    verify()
