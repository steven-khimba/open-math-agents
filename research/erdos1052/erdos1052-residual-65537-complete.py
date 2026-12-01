"""Verify the complete exclusion of direct binary transfer 65537 at a=16."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path


DIRECT_BRANCHES = (
    '73-541-closed',
    '73-577',
    '73-sixths',
    '73-961',
    '109-157-closed',
    '109-sixth',
)


def verify(frontiers_only=False):
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    initial = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    odd_exponent = run_path(str(directory / 'erdos1052-residual-65537.py'))
    frontier = run_path(str(directory / 'erdos1052-residual-65537-73-frontier.py'))

    initial['verify_initial_prefixes']()
    odd_exponent['verify_odd_exponent']()
    frontier['verify']()
    if frontiers_only:
        return

    for suffix in DIRECT_BRANCHES:
        certificate = run_path(str(directory / f'erdos1052-residual-65537-{suffix}.py'))
        certificate['verify']()
    print('Direct binary transfer 65537 at exponent 16 is excluded.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--frontiers-only', action='store_true',
                        help='Check the initial cases and all sixth-component lists.')
    verify(parser.parse_args().frontiers_only)
