"""Close the direct transfer-65537 branch with fifth 73 and sixth 577."""

from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    common = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    six = run_path(str(directory / 'erdos1052-residual-65537-73-577-six.py'))
    six['verify']()
    prefix, q = six['PREFIX'], fermat['TRANSFER']

    residual = {
        'TARGET': Fraction(1 << 17, q),
        'COST': 17,
        'RESERVED': set(),
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': binary['twos'],
        # The remaining eight components have cost one. The bound can
        # use 3 and 7 because 5 and 13 have already filled their supply.
        'MASS_EXCLUDED_SUCCESSORS': {3, 7},
        'avoids_reserved': lambda w: w <= prefix[-1] or (w % 12 == 1 and gcd(w + 1, 7) == 1),
    }
    replay = common['verify_prefixes']
    # Bounding the cache affects storage only.
    replay.__globals__['cache'] = lru_cache(maxsize=200_000)
    assert not replay(
        (prefix,), residual, gaps['primes_below'], binary['factor_counts'], 1_000_000,
        segment_limit=100_000_000, factor_limit=10**12,
        minimum_exponents={q: 2}, minimum_repeated=1,
        count_parity=fermat['remaining_count_parity'],
    )


if __name__ == '__main__':
    verify()
