"""Exhaust the possible sixth components after (3, 5, 7, 13, 73)."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73)
SIXTHS = (541, 577, 613, 673, 709, 877, 961)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    common = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    suffix = run_path(str(directory / 'erdos1052-residual-65537-suffix-cap.py'))
    suffix['verify']()

    q, twos = fermat['TRANSFER'], binary['twos']
    replay = common['verify_prefixes']
    # Bounding the cache affects storage only.
    replay.__globals__['cache'] = lru_cache(maxsize=200_000)
    residual = {
        'TARGET': Fraction(1 << 17, q),
        'COST': 17,
        'RESERVED': set(),
        'MASS_EXCLUDED_SUCCESSORS': {3, 7},
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': twos,
        'avoids_reserved': lambda w: w <= PREFIX[-1] or (
            w % 3 == 1 and (w + 1) % 7 != 0 and twos(w + 1) <= 3
        ),
    }
    frontier = replay(
        (PREFIX,), residual, gaps['primes_below'], binary['factor_counts'], 100_000,
        prefix_length=6, segment_limit=10**7, factor_limit=10**10,
        minimum_exponents={q: 2}, minimum_repeated=1,
        count_parity=fermat['remaining_count_parity'],
    )
    expected = {PREFIX: tuple((*PREFIX, w) for w in SIXTHS)}
    assert frontier == expected, frontier
    print(f'{PREFIX}: the sixth component is one of {SIXTHS}.')


if __name__ == '__main__':
    verify()
