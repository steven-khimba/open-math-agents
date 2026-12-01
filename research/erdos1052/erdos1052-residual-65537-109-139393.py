"""Close the entire seventh-prefix 139393 branch for transfer 65537."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157, 139393)
TRANSFER = 65537


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    common = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    case, = (case for case in caps['CASES'] if case[0][:-1] == PREFIX)
    caps['verify_case'](*case, binary['factor_counts'], binary['twos'], gaps['primes_below'])

    residual = {
        'TARGET': Fraction(1 << 17, TRANSFER),
        'COST': 17,
        'RESERVED': set(),
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': binary['twos'],
        'avoids_reserved': lambda value: True,
    }
    replay = common['verify_prefixes']
    # The cache bound changes only how many previous computations are retained.
    replay.__globals__['cache'] = lru_cache(maxsize=200_000)
    assert TRANSFER % 3 == TRANSFER % 5 == 2 and TRANSFER**2 % 5 == 4
    # The fixed prefix saturates 3 and 5, so the transfer exponent is a multiple of four.
    assert not replay(
        (PREFIX,), residual, gaps['primes_below'], binary['factor_counts'], 1_000_000,
        segment_limit=100_000_000, factor_limit=10**12,
        minimum_exponents={TRANSFER: 4}, minimum_repeated=1,
        count_parity=fermat['remaining_count_parity'], certified_exclusions={case[0]},
    )


if __name__ == '__main__':
    verify()
