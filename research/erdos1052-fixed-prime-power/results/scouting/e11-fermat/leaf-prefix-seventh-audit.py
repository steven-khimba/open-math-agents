"""Verify the exact-six projections and derive menus for the seventh leaf."""

import argparse
from fractions import Fraction
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'cyclotomic'))
from check_e11_fork_threshold import additional_reciprocal_mass
from check_interleaved_pure_chain_gain import screened_starts


ROOT = Path(__file__).parent
PROVED = re.compile(r'proved nodes=(\d+) splits=0 max_bits=\d+')
CAPPED = re.compile(r'incomplete: node limit nodes=(\d+) splits=0 max_bits=\d+')
ERROR = Fraction(1, 2**95)
SEVEN_CAP = 350_000


def leaf_charge(label):
    shift = label + 1
    charge = 0
    while shift % 3 == 0:
        shift //= 3
        charge += 1
    return charge


def menu(row, bits):
    free = 5 - sum(map(leaf_charge, row))
    gap = Fraction(1, 2**bits) - ERROR
    label_bits = max(row[-1].bit_length(), bits - 10)
    while True:
        cutoff = 2**label_bits
        if 4 * Fraction(cutoff, cutoff - 1) * additional_reciprocal_mass(cutoff, free) < gap:
            break
        label_bits += 1
    candidates = []
    for p, cost in screened_starts(label_bits):
        if p <= row[-1] or cost > free:
            continue
        loss = 4 * Fraction(1, p - 1) + 4 * Fraction(p + 1, p) * additional_reciprocal_mass(p, free - cost)
        if loss >= gap:
            candidates.append(p)
    return label_bits, candidates


def audit_continuation(ledger, cap, menus, checker, excluded):
    seen = set()
    for line in ledger.read_text().splitlines():
        a, b, c, d, p, code, output = line.split(maxsplit=6)
        row, p = tuple(map(int, (a, b, c, d))), int(p)
        key = (*row, p)
        assert p in menus[row] and key not in seen and p not in excluded[row]
        seen.add(key)
        if code == '0':
            match = PROVED.fullmatch(output)
            assert match and 0 < int(match[1]) <= cap
            excluded[row].add(p)
            if checker:
                task = [checker.resolve(), 'e11-fermat', '95', match[1], '0', '1', '0', *map(str, key)]
                replay = subprocess.run(task, capture_output=True, text=True, check=True)
                assert replay.stdout.strip() == output
        else:
            match = CAPPED.fullmatch(output)
            assert code == '2' and match and int(match[1]) == cap + 1


def audit_continuations(ledgers, menus, checker):
    excluded = {row: set() for row in menus}
    for ledger, cap in ledgers:
        audit_continuation(ledger, cap, menus, checker, excluded)
    print('excluded seventh-leaf options:', sum(map(len, excluded.values())))
    for row, options in excluded.items():
        if not (menus[row] - options):
            print('prefix excluded:', *row)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--continuations', type=Path)
    parser.add_argument('--retry', nargs=2, action='append', metavar=('LEDGER', 'CAP'), default=[])
    parser.add_argument('--seven-checker', type=Path)
    args = parser.parse_args()
    studied = {tuple(map(int, row.split()[:4])) for row in
               (ROOT / 'leaf-prefix-unary-thresholds.out').read_text().splitlines()[:-1]}
    studied -= {tuple(map(int, row.split()[:4])) for row in
                (ROOT / 'leaf-prefix-events.out').read_text().splitlines() if row.split()[4] == '0'}
    studied -= {(23, 31, 127, 191), (23, 31, 127, 6143)}
    seen = set()
    total = 0
    menus = {}
    for line in (ROOT / 'leaf-prefix-six.out').read_text().splitlines():
        a, b, c, d, bits, code, output = line.split(maxsplit=6)
        row = tuple(map(int, (a, b, c, d)))
        bits = int(bits)
        match = PROVED.fullmatch(output)
        assert row in studied and row not in seen and code == '0' and match
        seen.add(row)
        if args.checker:
            task = [args.checker.resolve(), 'e11-fermat', str(bits), match[1], '0', '1', '0', *map(str, row)]
            replay = subprocess.run(task, capture_output=True, text=True, check=True)
            assert replay.stdout.strip() == output
        bound, candidates = menu(row, bits)
        total += len(candidates)
        menus[row] = set(candidates)
        print(*row, 'gap', bits, 'leaf bits', bound, 'options', len(candidates), *candidates)
    assert seen == studied
    print('total seventh-leaf options:', total)
    if args.continuations:
        ledgers = [(args.continuations, SEVEN_CAP)]
        ledgers.extend((Path(ledger), int(cap)) for ledger, cap in args.retry)
        audit_continuations(ledgers, menus, args.seven_checker)
