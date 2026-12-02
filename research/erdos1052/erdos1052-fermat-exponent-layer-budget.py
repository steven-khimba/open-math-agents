#!/usr/bin/env python3
"""Verify the finite order and successor data for the simple-5 layer budget."""

from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))


def order(base, prime):
    return next(e for e in range(1, prime) if pow(base, e, prime) == 1)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    assert tuple(order(641, q) for q in (3, 5, 17)) == (2, 1, 16)
    assert tuple(order(205441, q) for q in (3, 5, 17)) == (1, 1, 4)
    assert (205441**2 + 1) % (2 * 17**2) == 0
    assert SOURCE['FACTOR']((205441 + 1) // 2) == {139: 1, 739: 1}

    bases = [SOURCE['known_successor'](2**phase) for phase in range(6)]
    assert tuple(map(len, bases)) == (2, 1, 2, 3, 4, 2)
    assert all(3 not in factors for factors in bases[1:])
    assert all(5 not in factors for factors in bases)
    assert tuple(i for i, factors in enumerate(bases) if 17 in factors) == (3,)
    internal_slots = (16, 15, 14, 14, 14, 14)
    exterior_slots = (0, 0, 0, 1, 0, 0)
    caps = tuple(interior + exterior - len(factors) + 1 for interior, exterior, factors
                 in zip(internal_slots, exterior_slots, bases, strict=True))
    assert caps == (15, 15, 13, 13, 11, 13)
    assert max(*caps, 14) < 2**4
    assert max(14 - 2 + 1, 13) < 2**4
    fixed = {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}
    incoming = SOURCE['ORDERED']['TWO_SIMPLE']['incoming_for'](fixed, SOURCE['FACTOR'])
    assert {p: e - incoming[p] for p, e in fixed.items()} == {13: 1, 29: 1, 3: 1, 7: 1, 11: 2}
    assert tuple(order(641, q) for q in (3, 5, 7, 11, 13, 29, 61)) == (2, 1, 3, 5, 6, 28, 60)
    assert tuple(order(205441, q) for q in (3, 5, 7, 11, 13, 29, 61)) == (1, 1, 6, 5, 12, 14, 60)
    assert SOURCE['FACTOR']((205441**2 + 1) // 2) == {17: 2, 73_020_769: 1}
    assert (pow(641, 3, 2 * 3**2) + 1) % (2 * 3**2) == 0
    central_caps = tuple(interior + exterior - len(factors) + 1 for interior, exterior, factors
                         in zip((11, 12, 11, 11, 11, 11), (1, 1, 0, 0, 0, 0), bases, strict=True))
    assert central_caps == (11, 13, 10, 9, 8, 10)
    assert max(*central_caps, 11) < 2**4
    assert max(10 + 2 - 2 + 1, 11 + 1 - 2 + 1, 10) < 2**4
    print('Both simple pairs exclude four distinct odd prime factors in either central exponent.')

    # Each large-exponent block described in the companion note exceeds 641^107.
    assert 641**108 > 218 * 641**107
    assert 641**326 > 326**3 * 641**321
    assert 641**128 > 2 * 641**107
    assert max(15 * 7, 11 * 9) <= 107
    assert 641**432 > 218 * 641**431
    assert 641**1304 > 1304**3 * 641**1293
    assert max(14 * 30, 11 * 39) <= 431
    baseline = 1_034_849
    assert all(max(factors) >= baseline for factors in bases[2:])
    prime = 8_200_007_297
    assert SOURCE['FACTOR'](prime) == {prime: 1}
    assert pow(641, 64, prime) == prime - 1
    assert 34 * baseline**30 < 641**128 + 1


if __name__ == '__main__':
    verify()
