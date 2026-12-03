"""Verify the optional-charge partition and the depth-eleven shards."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).parent
PREFIX = [23, 31, 127, 383, 131071, 524287]
CAP = 1_300_000
CHECKER_SHA = 'afb0f3b4bb4f042ac296ba53e1914c867450910d37128193ebed4bdf9b0d0274'
TERMINAL = re.compile(r'proved nodes=(\d+) splits=(\d+) max_bits=(\d+)')


def rows(path):
    pending = {}
    for line in (HERE / path).read_text().splitlines():
        key, status, output = line.split(maxsplit=2)
        assert status == '0' and TERMINAL.fullmatch(output), line
        assert int(key) not in pending, line
        pending[int(key)] = output
    return pending


def replay(executable, charge, cap, depth, count, shard, expected):
    env = dict(os.environ, E11_OPTIONAL_LEAF_CHARGE=str(charge))
    command = [str(executable.resolve()), 'e11-fermat', '114', *map(str, (cap, depth, count, shard, *PREFIX))]
    run = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert run.stdout.strip() == expected


def check(executable=None):
    assert hashlib.sha256((HERE / 'eight-tight.cpp').read_bytes()).hexdigest() == CHECKER_SHA
    positive = rows('tight-131071-524287-charge.out')
    evens = rows('tight-zero-shards-even.out')
    odds = rows('tight-zero-shards-odd.out')
    assert set(positive) == {1, 2, 3}
    assert set(evens) == {0, 2, 4, 6}
    assert set(odds) == {1, 3, 5, 7}
    census = (HERE / 'tight-zero-shards-census.out').read_text().strip()
    assert TERMINAL.fullmatch(census)
    count = int(TERMINAL.fullmatch(census).group(2))
    assert count == 1555
    shards = evens | odds
    assert all(int(TERMINAL.fullmatch(row).group(2)) == count for row in shards.values())
    assert all(int(TERMINAL.fullmatch(row).group(2)) == 0 for row in positive.values())
    if executable:
        replay(executable, 0, 100000, 11, 1000000, 999999, census)
        for charge, expected in positive.items():
            replay(executable, charge, CAP, 0, 1, 0, expected)
        for shard, expected in shards.items():
            replay(executable, 0, CAP, 11, 8, shard, expected)
    return count, sum(int(TERMINAL.fullmatch(row).group(1)) for row in list(shards.values()) + list(positive.values()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    args = parser.parse_args()
    count, nodes = check(args.checker)
    print(f'4 charge classes excluded; {count} depth-eleven calls; {nodes} replay nodes')
