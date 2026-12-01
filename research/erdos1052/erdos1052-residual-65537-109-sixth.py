"""Replay the complete sixth-component exclusions after 3, 5, 7, 13, 109."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109)
EXCLUDED = {
    193: (*PREFIX, 193, 841, 9340957),
    241: (*PREFIX, 241, 457, 33493),
}


def verify(sixths=tuple(EXCLUDED)):
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    first_gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    transfer = fermat['TRANSFER']
    residual = {
        'TARGET': Fraction(1 << 17, transfer),
        'COST': 17,
        'RESERVED': set(),
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': binary['twos'],
        'avoids_reserved': lambda value: True,
    }
    for sixth in sixths:
        excluded = EXCLUDED[sixth]
        case, = (case for case in caps['CASES'] if case[0] == excluded)
        caps['verify_case'](*case, binary['factor_counts'], binary['twos'], first_gaps['primes_below'])
        assert not shared['verify_prefixes'](
            ((*PREFIX, sixth),), residual, first_gaps['primes_below'], binary['factor_counts'], 1_000_000,
            segment_limit=100_000_000, factor_limit=10**12,
            minimum_repeated=1, minimum_exponents={transfer: 2},
            count_parity=fermat['remaining_count_parity'],
            certified_exclusions=frozenset((excluded,)),
        )


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--sixth', type=int, choices=EXCLUDED)
    args = parser.parse_args()
    verify(tuple(EXCLUDED) if args.sixth is None else (args.sixth,))
