"""Run the ternary suffix scan and certify all resulting norm-orbit exclusions."""

import argparse
import ast
import hashlib
import json
import math
import os
import pathlib
import subprocess
import tempfile

from itertools import product


def pattern_length(square):
    length = 0
    while square:
        square, digit = divmod(square, 3)
        if digit == 2:
            raise ValueError('square contains a ternary 2')
        length += 1
    return length


def real_coefficients(modulus):
    a, b = 1, 0
    rows = []
    while True:
        rows.append((a, -2 * b % modulus))
        a, b = (-a - 4 * b) % modulus, (2 * a - b) % modulus
        if (a, b) == (1, 0):
            return rows


def norm_tables(coefficients):
    # The optional factor matrix is accepted by qfbsolve. Flag 3 includes
    # all solutions, including imprimitive ones, modulo proper automorphisms.
    commands = ['default(factor_proven,1); form=Qfb(1,0,2);']
    commands.extend(
        f'n={c}; f=factor(n); if(!vecprod(apply(isprime,f[,1])), error("unproved factor")); '
        'print(n,"|",Vec(mattranspose(f)),"|",qfbsolve(form,[n,f],3));'
        for c in coefficients
    )
    proc = subprocess.run(['gp', '-fq'], input='\n'.join(commands) + '\n',
                          text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    if proc.stderr.strip():
        raise RuntimeError(proc.stderr)
    lines = proc.stdout.splitlines()
    if len(lines) != len(coefficients):
        raise ValueError(f'{len(lines)} norm tables for {len(coefficients)} coefficients')
    for c, line in zip(coefficients, lines, strict=True):
        identifier, factor_text, pairs_text = line.split('|')
        if int(identifier) != c:
            raise ValueError(f'misordered norm certificate for {c}')
        factors = ast.literal_eval(factor_text.replace('~', ''))
        pairs = ast.literal_eval(pairs_text)
        signed = {(sx*x, sy*y) for x, y in pairs for sx, sy in product((-1, 1), repeat=2)}
        if (math.prod(p**e for p, e in factors) != c or
                any(p <= 2 or p % 2 == 0 or e <= 0 for p, e in factors) or
                len({p for p, _ in factors}) != len(factors)):
            raise ValueError(f'invalid factorisation for {c}: {factors}')
        # Z[sqrt(-2)] is norm-Euclidean. Each split prime allows e+1
        # conjugate exponent allocations, and the units contribute two signs.
        expected = (0 if any(p % 8 in (5, 7) and e % 2 for p, e in factors)
                    else 2*math.prod(e+1 for p, e in factors if p % 8 in (1, 3)))
        if len(signed) != expected or any(x*x+2*y*y != c for x, y in signed):
            raise ValueError(f'norm table failed exact count or norm check for {c}')
        yield factors, signed


def audit(scanner, bound, certificates):
    scanner_hash = hashlib.sha256(scanner.read_bytes()).hexdigest()
    raw_roots = subprocess.check_output([str(scanner), str(bound)])
    if hashlib.sha256(scanner.read_bytes()).hexdigest() != scanner_hash:
        raise RuntimeError('scanner executable changed during enumeration')
    roots = sorted(map(int, raw_roots.splitlines()))
    if not roots or len(roots) != len(set(roots)) or roots[0] < 1 or roots[-1] > bound:
        raise ValueError('invalid root list or bound')
    if any(b % 3 == 0 for b in roots):
        raise ValueError('root list contains a multiple of three')
    print(json.dumps({
        'bound': bound,
        'root_count': len(roots),
        'scanner_sha256': scanner_hash,
        'root_output_sha256': hashlib.sha256(raw_roots).hexdigest(),
    }, separators=(',', ':')), file=certificates)
    coefficients = [2*b*b + 3**pattern_length(b*b) for b in roots]
    cycles = [(p, real_coefficients(p)) for p in (
        8, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
        61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 137, 163,
    )]
    empty = excluded = unresolved = 0
    for b, c, (factors, pairs) in zip(roots, coefficients, norm_tables(coefficients), strict=True):
        obstructions = []
        for u, v in sorted(pairs):
            witness = next((m for m, rows in cycles
                            if all((a*u + d*v) % m != 1 for a, d in rows)), None)
            obstructions.append([u, v, witness])
        if not pairs:
            empty += 1
        elif all(m is not None for _, _, m in obstructions):
            excluded += 1
        else:
            unresolved += 1
            print('unresolved', b, c, [pair for pair in obstructions if pair[2] is None])
        print(json.dumps([b, c, factors, obstructions], separators=(',', ':')), file=certificates)
    print('bound', bound, 'patterns', len(roots), 'no norm pair', empty,
          'excluded by cycles', excluded, 'unresolved', unresolved)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scanner', type=pathlib.Path)
    parser.add_argument('bound', type=int)
    parser.add_argument('certificates', type=pathlib.Path)
    args = parser.parse_args()
    if args.bound < 1:
        parser.error('bound must be positive')
    scanner = args.scanner.resolve(strict=True)
    if args.certificates.exists() and args.certificates.samefile(scanner):
        parser.error('certificate output must differ from the scanner executable')
    with tempfile.NamedTemporaryFile('w', dir=args.certificates.parent, delete=False) as output:
        pending = pathlib.Path(output.name)
        try:
            audit(scanner, args.bound, output)
            output.close()
            os.replace(pending, args.certificates)
        finally:
            pending.unlink(missing_ok=True)
