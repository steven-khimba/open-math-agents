"""Close further sixth components after (3, 5, 7, 13, 73)."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path


def verify(selected=None):
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    common = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    six = run_path(str(directory / 'erdos1052-residual-65537-73-six.py'))
    if selected != 877:
        six['verify']()
    if selected in (None, 877):
        more_sixes = run_path(str(directory / 'erdos1052-residual-65537-73-541-six.py'))
        more_sixes['verify'](877)
    q = fermat['TRANSFER']
    replay = common['verify_prefixes']
    # Bounding the cache affects storage only.
    replay.__globals__['cache'] = lru_cache(maxsize=200_000)

    for sixth in (*six['FLOORS'], 877) if selected is None else (selected,):
        prefix = (*six['PREFIX'], sixth)
        saturated = {3, 5, 7} if sixth == 709 else {3, 7}
        saturated_product = prod(saturated)
        residual = {
            'TARGET': Fraction(1 << 17, q),
            'COST': 17,
            'RESERVED': set(),
            'MASS_EXCLUDED_SUCCESSORS': saturated,
            'SMALL_SIMPLE_LIMIT': 0,
            'twos': binary['twos'],
            # The eight remaining components have cost one. The supplied
            # exponents at the saturated bases cannot receive another unit.
            'avoids_reserved': lambda w: w <= sixth or (w % 4 == 1 and gcd(w + 1, saturated_product) == 1),
        }
        assert not replay(
            (prefix,), residual, gaps['primes_below'], binary['factor_counts'], 1_000_000,
            segment_limit=100_000_000, factor_limit=10**12,
            minimum_exponents={q: 2}, minimum_repeated=1,
            count_parity=fermat['remaining_count_parity'],
        )


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('sixth', type=int, nargs='?', choices=(613, 673, 709, 877))
    verify(parser.parse_args().sixth)
