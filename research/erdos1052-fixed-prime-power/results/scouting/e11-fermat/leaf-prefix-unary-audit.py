"""Verify prescribed-prefix unary exclusions and the resulting merge cutoffs."""

import argparse
from functools import cache
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from check_charged_unary_gap import check
from check_e11_fork_threshold import additional_reciprocal_mass, neutral_starts
from check_interleaved_pure_chain_gain import screened_starts


BASE = Path(__file__).parent
TARGET = Fraction(10935, 8192)
UNSCALED = Fraction(6561, 4096)
CORE = {5, 7, 17, 67, 83, 331, 661}


def charge(label):
    shift = label + 1
    j = 0
    while shift % 3 == 0:
        j += 1
        shift //= 3
    return j


def required_roots(row):
    return ((19, 1), (11, 1)) + tuple((p, charge(p)) for p in row)


@cache
def high_mass(y, free):
    return additional_reciprocal_mass(y, free)


def merge_bound(row, bits):
    free = 7 - sum(j for _, j in required_roots(row))
    loss = (Fraction(6, 5*2**bits) - Fraction(1, 2**94)) / UNSCALED
    neutral_candidates = neutral_starts(row[-1])
    for z in range(bits, bits + 10):
        for y in range(max(row[-1].bit_length(), bits-8), z+1):
            high = high_mass(1 << y, free)
            low = 6 + free + sum(label <= 1 << y for label in neutral_candidates)
            upper = high / 4 + high**2 + Fraction(2*(low//2), (1<<z)-1)
            if upper < loss:
                return y, z
    raise AssertionError((row, bits))


def verify_row(row, bits, cap, stats):
    roots = required_roots(row)
    absent_leaves = {
        p for p, _ in screened_starts(row[-1].bit_length())
        if p <= row[-1] and p not in row and p != 11
    }
    outcome = check(
        TARGET - Fraction(1, 1 << bits), TARGET, 95, 95, cap,
        7, 7 - sum(j for _, j in roots), CORE | absent_leaves, roots,
    )
    assert outcome == (True, *stats), row


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true', help='rerun closed numerical rows')
    args = parser.parse_args()
    baseline = {
        tuple(map(int, line.split()[:4]))
        for line in (BASE/'leaf-prefix-shared-parent.out').read_text().splitlines()
        if line.split()[4] != '0'
    }
    baseline.discard((23, 31, 53, 127))
    baseline.difference_update(
        tuple(map(int, line.split()[:4]))
        for line in (BASE/'leaf-prefix-matching-parent.out').read_text().splitlines()
        if line.split()[4] == '0'
    )
    checked = set()
    certificates = {}
    ledger = (BASE/'leaf-prefix-unary.out').read_text().splitlines()
    assert ledger[0] == '16 tuples' and len(ledger) == 17
    for line in ledger[1:]:
        fields = line.split()
        row = tuple(map(int, fields[:4]))
        bits = int(fields[4])
        assert row in baseline and row not in checked
        checked.add(row)
        if fields[5] != 'True':
            assert fields[5] == 'False' and int(fields[6]) == 2000001
            continue
        certificates[row] = (bits, 2000000, list(map(int, fields[6:])))
    assert checked == baseline
    extra = set()
    for line in (BASE/'leaf-prefix-unary-deep.out').read_text().splitlines():
        fields = line.split()
        row = tuple(map(int, fields[:4]))
        bits = int(fields[4])
        key = (row, bits)
        assert row in baseline and row not in certificates and key not in extra
        extra.add(key)
        cap = {76: 10_000_000, 84: 40_000_000}[bits]
        stats = list(map(int, fields[6:]))
        if fields[5] == 'True':
            assert 0 < stats[0] <= cap
            certificates[row] = (bits, cap, stats)
        else:
            assert fields[5] == 'False' and stats[0] == cap + 1
    for row, (bits, cap, stats) in certificates.items():
        if args.replay:
            verify_row(row, bits, cap, stats)
        y, z = merge_bound(row, bits)
        print(*row, 'gap', bits, 'leaf bits', y, 'supplier bits', z)
    print('compulsory-merge certificates:', len(certificates), 'of', len(checked))
