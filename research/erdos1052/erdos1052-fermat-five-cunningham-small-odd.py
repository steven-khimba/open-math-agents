"""Certify small-odd-part exclusions from the Cunningham base 5 plus table."""

from argparse import ArgumentParser
from ast import literal_eval
from pathlib import Path
import re
from runpy import run_path
from subprocess import run


DIRECTORY = Path(__file__).parent
TWO_LARGE = run_path(str(DIRECTORY / 'erdos1052-fermat-five-two-large.py'))
FACTOR = TWO_LARGE['FACTOR']
OUTSIDE_CAP = TWO_LARGE['OUTSIDE_CAP']

STAGES = (
    (641, 5, 14, 246, 145),
    (641, 6, 14, 497, 311),
    (641, 7, 14, 1003, 555),
    (205_441, 5, 13, 239, 137),
    (205_441, 6, 13, 484, 298),
)


def read_table(path):
    lines = path.read_text().split('Table 5+', 1)[1].split('Table 6-', 1)[0].splitlines()
    rows = {}
    exponent = None
    for line in lines[3:]:
        match = re.match(r'^ {0,3}(\d+)\s{2,}(.*)$', line)
        if match:
            exponent = int(match[1])
            rows[exponent] = match[2].strip()
        elif exponent is not None and line.strip() and 'Table' not in line:
            rows[exponent] = rows[exponent].rstrip('\\') + line.strip()
    return rows


def layer_divisors(exponent):
    return [d for d in range(1, exponent + 1) if exponent % d == 0 and exponent // d % 2]


def possible_factors(rows, limit, minimum):
    layers = {}
    known = {}
    for exponent in range(1, limit + 1):
        layer = (5**exponent + 1) // 2
        for divisor in layer_divisors(exponent)[:-1]:
            assert layer % layers[divisor] == 0
            layer //= layers[divisor]
        layers[exponent] = layer

        # The table lists factors of this layer alone. It references the
        # inherited layers in parentheses, and Pn denotes an n-digit cofactor.
        row = re.sub(r'^\([^)]*\)\s*', '', rows.get(exponent, ''))
        parts = [part.strip().rstrip('*') for part in row.split('.') if part.strip()]
        cofactor = layer
        possible = set()
        for part in parts:
            if part.isdigit():
                factor = int(part)
                if factor > minimum and cofactor % factor == 0:
                    possible.add(factor)
                while cofactor % factor == 0:
                    cofactor //= factor
        if cofactor > minimum and f'P{len(str(cofactor))}' in parts:
            possible.add(cofactor)
        known[exponent] = possible
    return known


def prove_primes(candidates):
    values = sorted(candidates)
    expression = f'v={values};print(vector(#v,i,isprime(v[i])))\n'
    result = run(['gp', '-fq', '-s', '134217728'], input=expression, text=True,
                 capture_output=True, check=True)
    proven = literal_eval(result.stdout)
    assert proven == [1] * len(values), result.stderr


def verify(path):
    rows = read_table(path)
    minimum = min(2**(width - size) * OUTSIDE_CAP for _, size, width, *_ in STAGES)
    known = possible_factors(rows, max(stage[3] for stage in STAGES), minimum)
    witnesses = set()
    results = []
    for seed, size, width, limit, expected in STAGES:
        threshold = 2**(width - size) * OUTSIDE_CAP
        admissible = set()
        excluded = set()
        for exponent in range(7, limit + 1):
            if exponent % 2 and exponent % 3 == 0:
                continue
            if seed == 205_441 and exponent % 64 == 32:
                continue
            divisors = layer_divisors(exponent)
            if max(FACTOR(exponent)) >= 257 or len(divisors) > (13 if seed == 641 else 12):
                continue
            admissible.add(exponent)
            if exponent < 32:
                continue
            factors = set.union(*(known[d] for d in divisors))
            large = sorted(factor for factor in factors if factor > threshold
                           and pow(5, exponent, factor) == factor - 1)
            if len(large) >= 2:
                excluded.add(exponent)
                witnesses.update(large[:2])
        assert len(excluded) >= expected, (seed, size, len(excluded), expected)
        results.append((seed, size, admissible, excluded))

    prove_primes(witnesses)
    print(f'PARI/GP certified {len(witnesses)} witness primes.')
    for seed, size, admissible, excluded in results:
        print(f'Seed {seed}, size {size}: excluded {len(excluded)} of {len(admissible)} exponents.')
        print('Remaining by this test:', ', '.join(map(str, sorted(admissible - excluded))))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path, help='Cunningham main table pmain1126a.txt')
    verify(parser.parse_args().table)
