"""Certify return and terminal localisation at binary transfer 243."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path
from subprocess import run


HERE = Path(__file__).parent
TOTAL = Fraction(243, 128)
LAYER4 = Fraction(459, 256)
LAYER8 = Fraction(6939, 4096)
INITIAL4 = frozenset({17})
INITIAL8 = frozenset({11, 43, 257})


def verify_gaps(*, deep):
    pure = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))
    verify = run_path(str(HERE / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    cases = (
        (TOTAL, 2, 44, set(), None, 9370),
        (LAYER4, 2, 32, INITIAL4, None, 3101),
        (LAYER8, 2, 48, INITIAL8, None, 31809),
        (LAYER4, 1, 8, INITIAL4, None, 82),
        (LAYER8, 1, 16, INITIAL8, None, 216),
        (TOTAL, 5, 24, {5}, None, 534),
        (TOTAL, 5, 24, {7}, None, 683),
        (LAYER4, 3, 40, INITIAL4 | {31}, None, 5150),
        (LAYER8, 3, 40, INITIAL8 | {31}, None, 6479),
        (TOTAL, 4, 40, set(), 5, 3275),
        (TOTAL, 4, 44, set(), 7, 6049),
        (LAYER4, 3, 32, INITIAL4, 5, 3335),
        (LAYER4, 3, 40, INITIAL4, 7, 4026),
        (LAYER4, 3, 44, INITIAL4, 31, 21083),
        (LAYER8, 3, 24, INITIAL8, 5, 681),
        (LAYER8, 3, 40, INITIAL8, 7, 3973),
        (LAYER8, 3, 40, INITIAL8, 31, 30472),
    )
    if deep:
        cases += (
            (TOTAL, 3, 52, set(), None, 298660),
            (LAYER4, 3, 60, INITIAL4, None, 816812),
            (LAYER8, 3, 56, INITIAL8, None, 990657),
        )
    for centre, budget, bits, omitted, unsupplied, expected in cases:
        def allowed(prime):
            return prime not in omitted and (unsupplied is None or (prime + 1) % unsupplied != 0)

        def pure_vertices(*args):
            for prime, children in pure['next_vertices'](*args):
                if allowed(prime):
                    yield prime, children

        def could_be_prime(prime):
            return allowed(prime) and pure['could_be_prime'](prime)

        width = Fraction(1, 2**bits)
        states, _ = verify(centre - width, centre, pure_vertices, could_be_prime,
                           base=3, budget=budget, omit_three=True)
        assert states == expected
        assert 2 * (Fraction(1, 2**(bits + 3)) + Fraction(10, 2**(bits + 5))) < width
        print(f'{centre}, budget {budget}, width 2^-{bits}, omitting {sorted(omitted)}, '
              f'unsupplied prime {unsupplied}: '
              f'{states} states.')


def verify_pratt():
    script = HERE / 'erdos1052-transfer243-pratt-sieve.gp'
    result = run(['gp', '-q', '-f', str(script)], input='', text=True, capture_output=True, check=False)
    if result.returncode or '***' in result.stdout + result.stderr or result.stderr.strip():
        raise SystemExit(result.stderr or result.stdout or 'PARI/GP did not finish.')
    if ('Certified 39 Fermat stages.' not in result.stdout
            or 'Certified 32 odd-prime exponents through 251.' not in result.stdout):
        raise SystemExit('PARI/GP did not reach the final certificate.')
    print(result.stdout.strip())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so the certificate assertions are checked.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--pratt', action='store_true', help='also replay the PARI/GP seed witnesses')
    parser.add_argument('--deep', action='store_true', help='also replay the full-budget phase exclusions')
    options = parser.parse_args()
    verify_gaps(deep=options.deep)
    if options.pratt:
        verify_pratt()
