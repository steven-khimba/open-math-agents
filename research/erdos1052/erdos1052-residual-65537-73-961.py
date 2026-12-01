"""Exclude the direct transfer-65537 continuation after 73/961."""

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
    six = run_path(str(directory / 'erdos1052-residual-65537-73-961-six.py'))
    six['verify']()

    q, prefix = fermat['TRANSFER'], six['PREFIX']
    exclusions = set()
    for ending in (91513, 52201):
        leaf = run_path(str(directory / f'erdos1052-residual-65537-73-{ending}.py'))
        leaf['verify_stalled_prefix']()
        exclusions.add(leaf['PREFIX'])

    replay = common['verify_prefixes']
    # Bounding the cache affects storage only.
    replay.__globals__['cache'] = lru_cache(maxsize=200_000)
    residual = {
        'TARGET': Fraction(1 << 17, q),
        'COST': 17,
        'RESERVED': set(),
        'MASS_EXCLUDED_SUCCESSORS': {3, 7, 13},
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': binary['twos'],
        # All eight remaining components have unit cost. The exponents
        # at 3, 7 and 13 are already fully supplied.
        'avoids_reserved': lambda w: w <= prefix[-1] or (w % 12 == 1 and gcd(w + 1, 91) == 1),
    }
    assert not replay(
        (prefix,), residual, gaps['primes_below'], binary['factor_counts'], 1_000_000,
        segment_limit=100_000_000, factor_limit=10**12,
        minimum_exponents={q: 2}, minimum_repeated=1,
        count_parity=fermat['remaining_count_parity'], certified_exclusions=exclusions,
    )


if __name__ == '__main__':
    verify()
