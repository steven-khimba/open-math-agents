"""Audit every normalised root with a given ternary square width."""

import argparse
import hashlib
import json
import math
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from norm_tables import norm_tables, pattern_length, real_coefficients

BASE = Path(__file__).parent.resolve()


def enumerate_shard(scanner, mode, shard, checkpoint_dir, lower, upper):
    checkpoint = checkpoint_dir / f'{mode}-{shard}.txt'
    if checkpoint.exists():
        return list(map(int, checkpoint.read_bytes().splitlines()))

    output = subprocess.check_output(
        [str(scanner), str(lower), str(upper), mode, str(shard)]
    )
    roots = list(map(int, output.splitlines()))
    if len(roots) != len(set(roots)) or any(
        b % 3 == 0 or not lower <= b <= upper for b in roots
    ):
        raise ValueError(f'invalid root stream in {mode} shard {shard}')
    with tempfile.NamedTemporaryFile(dir=checkpoint_dir, delete=False) as scratch:
        pending = Path(scratch.name)
        try:
            scratch.write(output)
            scratch.close()
            os.replace(pending, checkpoint)
        finally:
            pending.unlink(missing_ok=True)
    return roots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('width', type=int, nargs='?', default=78)
    parser.add_argument('--scanner', required=True, type=Path)
    parser.add_argument('--output-dir', type=Path, default=BASE / '.audit-run')
    parser.add_argument('--jobs', type=int, default=6)
    args = parser.parse_args()
    width = args.width
    if not 1 <= width <= 81:
        parser.error('the scanner input type supports widths 1 through 81')
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    lower = math.isqrt(3**(width-1)-1)+1
    upper = math.isqrt((3**width - 1)//2)
    if upper >= 2**64:
        parser.error('the upper endpoint exceeds the scanner input type')
    scanner = args.scanner.resolve(strict=True)
    output_dir = args.output_dir.resolve()
    output = output_dir / f'oeis402459-width{width}.jsonl'
    if output.exists() and output.samefile(scanner):
        parser.error('certificate output must differ from the scanner executable')
    scanner_hash = hashlib.sha256(scanner.read_bytes()).hexdigest()
    checkpoint_dir = output_dir / f'width{width}-shards-{lower}-{upper}-{scanner_hash}'
    checkpoint_dir.mkdir(exist_ok=True, parents=True)
    roots = {'paired': [], 'unpaired': []}
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {
            pool.submit(enumerate_shard, scanner, mode, shard, checkpoint_dir, lower, upper): (mode, shard)
            for shard in range(8) for mode in roots
        }
        for future in as_completed(futures):
            mode, shard = futures[future]
            values = future.result()
            roots[mode].extend(values)
            print(f'{mode} shard {shard} completed, {len(values)} roots', flush=True)

    for values in roots.values():
        values.sort()
    b_values = roots['paired']
    if (b_values != roots['unpaired'] or len(b_values) != len(set(b_values)) or
            any(b % 3 == 0 or not lower <= b <= upper for b in b_values) or
            hashlib.sha256(scanner.read_bytes()).hexdigest() != scanner_hash):
        raise ValueError('invalid or inconsistent root streams')
    digest = hashlib.sha256(''.join(f'{b}\n' for b in b_values).encode()).hexdigest()
    print(f'Both enumerations agreed on all {len(b_values)} roots, SHA-256 {digest}', flush=True)

    if any(pattern_length(b*b) != width for b in b_values):
        raise ValueError('unexpected ternary width')
    moduli = [8, 16, 32, 64, *(
        p for p in range(5, 331, 2)
        if all(p % trial for trial in range(3, math.isqrt(p)+1, 2))
    )]
    cycles = [(m, real_coefficients(m)) for m in moduli]
    empty = excluded = unresolved = 0
    with tempfile.NamedTemporaryFile('w', dir=output_dir, delete=False) as scratch:
        pending = Path(scratch.name)
        try:
            print(json.dumps({'lower': lower, 'upper': upper, 'width': width,
                              'root_count': len(b_values), 'root_sha256': digest,
                              'scanner_sha256': scanner_hash}),
                  file=scratch)
            coefs = [2*b*b + 3**width for b in b_values]
            for b, c, (factors, pairs) in zip(
                b_values, coefs, norm_tables(coefs), strict=True
            ):
                witnesses = []
                for u, v in sorted(pairs):
                    modulus = next((m for m, cycle in cycles if
                                    all((x*u + y*v) % m != 1 for x, y in cycle)), None)
                    witnesses.append([u, v, modulus])
                if not witnesses:
                    empty += 1
                elif any(m is None for _, _, m in witnesses):
                    unresolved += 1
                    print(f'Unresolved root {b}')
                else:
                    excluded += 1
                print(json.dumps([b, c, factors, witnesses], separators=(',', ':')), file=scratch)
            scratch.close()
            os.replace(pending, output)
        finally:
            pending.unlink(missing_ok=True)
    print(f'completed {len(b_values)} roots, empty {empty}, excluded {excluded}, unresolved {unresolved}')


if __name__ == '__main__':
    main()
