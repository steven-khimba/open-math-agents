"""Force five repeats after (73, 673) in the transfer-4033 residual."""

from argparse import ArgumentParser
from functools import lru_cache
from pathlib import Path
from runpy import run_path


PREFIX = (73, 673)


def verify(replay=False):
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    bounds = run_path(str(directory / 'erdos1052-residual-4033-fifth-73.py'))
    second = PREFIX[-1]
    bounds['UNKNOWN_BASE_CASES'][second] = (20_000, (19, 23, 61, 349, 1459))
    bounds['verify']((second,))
    if not replay:
        return

    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    prefixes = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    prefixes['verify_strong_connectivity'](residual)
    support = run_path(str(directory / 'erdos1052-residual-4033-coprime-support.py'))
    support['verify']()
    check_prefixes = prefixes['verify_prefixes']
    # Bounding the cache affects storage only.
    check_prefixes.__globals__['cache'] = lru_cache(maxsize=200_000)
    open_prefixes = check_prefixes(
        (PREFIX,), residual, gaps['primes_below'], binary['factor_counts'], 1_500_000,
        segment_limit=100_000_000, factor_limit=10**12,
        require_strong=True, minimum_repeated=5,
        certified_exclusions=set(support['PREFIXES']),
    )
    print(f'Remaining open starts: {tuple(open_prefixes)}')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true', help='also replay the full branch')
    verify(replay=parser.parse_args().replay)
