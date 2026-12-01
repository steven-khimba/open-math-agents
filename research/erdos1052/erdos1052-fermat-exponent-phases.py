#!/usr/bin/env python3
"""Replay the remaining Fermat exclusions with known successor factors."""

from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    cases = (
        ((5, 17), {5: 1, 17: 1}, {3: 5, 7: 3, 11: 3, 13: 3},
         ((16, (27_149, 519_264_184_556)),)),
        ((13, 29), {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}, {5: 7, 17: 3, 19: 4},
         ((8, (246_050, 36_539_258_835_084)), (16, (3859, 28_240_584_784)),
          (32, (314_527, 36_538_995_780_942)))),
    )
    for pair, fixed, floors, phases in cases:
        for divisor, expected in phases:
            result = SOURCE['ORDERED']['branch'](
                fixed, floors, SOURCE['FACTOR'], THIRTEEN['first_exponent'], relaxed_row=(641, divisor),
                known_successor=SOURCE['known_successor'](divisor),
            )
            assert result == expected, (pair, divisor, result)
            print(f'Pair {pair}: odd multiples of {divisor} on 641 excluded in {result[0]:,} states.', flush=True)


if __name__ == '__main__':
    verify()
