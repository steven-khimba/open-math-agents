"""Verify the disjoint shared-parent continuation ledger."""

import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).parent
BASE_HASH = "aac88ed167f067cd56c75691e8fffbf480d7a4daae92c2cae00e6f7707739b18"
PATCH_BASE_HASH = "b414760b583ffa34f65f6f480349e54a3ad8e6ecbc0c8d51f80977f6260a250b"
MATCHING_SEED = (23, 31, 53, 127)
PROVED = re.compile(r"proved nodes=(\d+) splits=0 max_bits=\d+")
NODE_CAP = re.compile(r"incomplete: node limit nodes=(\d+) splits=0 max_bits=\d+")


def verify_ledger(ledger, worklist, checker, bits, cap, complete=True):
    seen = set()
    remaining = set()
    closed = set()
    nodes = 0
    for line in ledger.read_text().splitlines():
        p3, p4, p5, p6, exit_code, output = line.split(maxsplit=5)
        row = tuple(map(int, (p3, p4, p5, p6)))
        assert row in worklist and row not in seen
        seen.add(row)
        expected = PROVED.fullmatch(output) if exit_code == '0' else NODE_CAP.fullmatch(output)
        assert expected, (row, exit_code, output)
        count = int(expected[1])
        if exit_code == '0':
            assert 0 < count <= cap
            closed.add(row)
            nodes += count
            if checker:
                task = [str(checker.resolve()), "e11-fermat", str(bits), str(count),
                        "0", "1", "0", *map(str, row)]
                returned = subprocess.run(task, capture_output=True, text=True, check=True)
                assert returned.stdout.strip() == output
        else:
            assert exit_code == '2' and count == cap + 1
            remaining.add(row)
    assert (not complete or seen == worklist) and not remaining & closed
    return closed, worklist - closed, nodes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--matching-checker', type=Path)
    parser.add_argument('--matching-ledger', type=Path)
    parser.add_argument('--event-checker', type=Path)
    parser.add_argument('--event-ledger', type=Path)
    args = parser.parse_args()
    if args.event_ledger and not args.matching_ledger:
        parser.error('--event-ledger requires --matching-ledger')
    base = ROOT / 'leaf-prefix-audit.out'
    assert sha256(base.read_bytes()).hexdigest() == BASE_HASH
    assert sha256((ROOT / 'leaf-prefix-neutral-check.cpp').read_bytes()).hexdigest() == PATCH_BASE_HASH
    worklist = {tuple(map(int, row.split()[1:5])) for row in base.read_text().splitlines()
                if row.startswith('remaining ')}
    assert len(worklist) == 54
    closed, remaining, nodes = verify_ledger(
        ROOT / 'leaf-prefix-shared-parent.out', worklist, args.checker, 90, 800000,
    )
    assert len(closed) == 35 and len(remaining) == 19
    print(f"{len(closed)} additional exclusions, {len(remaining)} remaining, {nodes} successful nodes")
    assert MATCHING_SEED in remaining
    output = (ROOT / 'leaf-prefix-matching-parent-single.out').read_text().strip()
    match = PROVED.fullmatch(output)
    assert match
    if args.matching_checker:
        task = [str(args.matching_checker.resolve()), "e11-fermat", "90", match[1],
                "0", "1", "0", *map(str, MATCHING_SEED)]
        returned = subprocess.run(task, capture_output=True, text=True, check=True)
        assert returned.stdout.strip() == output
    matching = {MATCHING_SEED}
    if args.matching_ledger:
        verified, _, _ = verify_ledger(
            args.matching_ledger, remaining, args.matching_checker, 95, 3500000, complete=False,
        )
        matching.update(verified)
    print(f"{len(matching)} further exclusions, {len(remaining - matching)} remaining")
    if args.event_ledger:
        events, residual, nodes = verify_ledger(
            args.event_ledger, remaining - matching, args.event_checker,
            95, 12000000, complete=False,
        )
        print(f"{len(events)} event exclusions, {len(residual)} remaining, {nodes} successful nodes")
