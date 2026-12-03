"""Verify a depth-eleven partition of a prescribed leaf prefix."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import re
import subprocess


PARTITIONS = {
    (23, 31, 127, 191): (11, 8, 1679, 95),
    (23, 31, 127, 6143): (11, 8, 4324, 95),
    (31, 47, 127, 191): (15, 12, 14189, 95),
    (23, 31, 47, 71, 127): (15, 12, 57121, 117),
    (31, 47, 127, 383, 6143): (15, 8, 867, 117),
    (31, 47, 127, 383, 8191): (15, 8, 1655, 117),
}
CAP = 12_000_000
RESULT = re.compile(r'(proved|incomplete: node limit) nodes=(\d+) splits=(\d+) max_bits=\d+')


def command(checker, row, depth, count, shard, cap):
    bits = PARTITIONS[row][3]
    return [checker.resolve(), 'e11-fermat', str(bits), str(cap), str(depth),
            str(count), str(shard), *map(str, row)]


def audit(ledger, checker, row):
    depth, count, census, _ = PARTITIONS[row]
    seen = set()
    closed = set()
    nodes = 0
    for line in ledger.read_text().splitlines():
        shard, code, output = line.split(maxsplit=2)
        shard = int(shard)
        assert 0 <= shard < count and shard not in seen
        seen.add(shard)
        match = RESULT.fullmatch(output)
        assert match
        outcome, tally, splits = match.groups()
        tally, splits = int(tally), int(splits)
        if outcome == 'proved':
            assert code == '0' and 0 < tally <= CAP and splits == census
            closed.add(shard)
            nodes += tally
            if checker:
                got = subprocess.run(command(checker, row, depth, count, shard, tally),
                                     capture_output=True, text=True, check=True)
                assert got.stdout.strip() == output
        else:
            assert code == '2' and tally == CAP + 1 and splits <= census
    print(f'{len(closed)} of {count} shards excluded, {nodes} successful nodes')
    if len(closed) == count:
        print('Prefix', *row, 'excluded')
    return seen


def run_missing(ledger, checker, row, workers):
    depth, count, census, _ = PARTITIONS[row]
    ledger.touch(exist_ok=True)
    seen = audit(ledger, None, row)
    trunk = subprocess.run(command(checker, row, depth, census + 1, census, CAP),
                           capture_output=True, text=True, check=True)
    match = RESULT.fullmatch(trunk.stdout.strip())
    assert match and int(match.group(3)) == census

    def run(shard):
        result = subprocess.run(command(checker, row, depth, count, shard, CAP),
                                capture_output=True, text=True)
        output = result.stdout.strip()
        assert result.returncode in (0, 2) and RESULT.fullmatch(output), result
        return shard, result.returncode, output

    with ThreadPoolExecutor(max_workers=workers) as pool, ledger.open('a') as log:
        futures = [pool.submit(run, shard) for shard in range(count) if shard not in seen]
        for task in as_completed(futures):
            print(*task.result(), file=log, flush=True)
    audit(ledger, None, row)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', type=Path)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--run-missing', type=int, metavar='WORKERS')
    parser.add_argument('--prefix', type=int, nargs='+', default=(23, 31, 127, 191))
    args = parser.parse_args()
    row = tuple(args.prefix)
    if row not in PARTITIONS:
        parser.error('no saved census for this prefix')
    if args.run_missing is not None:
        if args.checker is None or args.run_missing < 1:
            parser.error('--run-missing requires a checker and a positive worker count')
        run_missing(args.ledger, args.checker, row, args.run_missing)
    else:
        audit(args.ledger, args.checker, row)
