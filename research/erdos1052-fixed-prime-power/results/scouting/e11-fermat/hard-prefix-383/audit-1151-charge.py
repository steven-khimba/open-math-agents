"""Check the final tenth-leaf cases for seventh leaf 1151."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).parent
BASE = [23, 31, 127, 383, 1151, 8191]
CAP = 950_000
CHECKER_SHA = 'afb0f3b4bb4f042ac296ba53e1914c867450910d37128193ebed4bdf9b0d0274'
TERMINAL = re.compile(r'proved nodes=(\d+) splits=(\d+) max_bits=(\d+)')
LAST_PAIR = (131071, 524287)
LAST_SHARDS = ('tight-1151-last-shards-even.out', 'tight-1151-last-shards-odd.out')
SUBDIVISION = 'tight-1151-last-shard1-subdivision.out'


def rerun(checker, charge, cap, depth, count, shard, pair, stdout):
    env = dict(os.environ, E11_OPTIONAL_LEAF_CHARGE=str(charge))
    cmd = [str(checker.resolve()), 'e11-fermat', '114', *map(str, (cap, depth, count, shard, *BASE, *pair))]
    result = subprocess.run(cmd, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == stdout


def check(checker=None):
    assert hashlib.sha256((HERE / 'eight-tight.cpp').read_bytes()).hexdigest() == CHECKER_SHA
    unresolved = set()
    for line in (HERE / 'ten-1151-8191-330k.out').read_text().splitlines():
        p9, p10, status, output = line.split(maxsplit=3)
        if status != '0':
            assert status == '2' and output.startswith('incomplete: node limit')
            unresolved.add((int(p9), int(p10)))
    assert unresolved == {
        (131071, 524287), (131071, 2147483647), (131071, 2305843009213693951),
        (524287, 2147483647), (524287, 2305843009213693951),
    }
    todo = {(p9, p10, j) for p9, p10 in unresolved for j in (0, 1)}
    seen = set()
    closed = set()
    nodes = 0
    for line in (HERE / 'tight-1151-charge-950k.out').read_text().splitlines():
        p9, p10, j, status, output = line.split(maxsplit=4)
        p9, p10, j = int(p9), int(p10), int(j)
        key = (p9, p10, j)
        assert key in todo and key not in seen
        seen.add(key)
        if status == '0':
            match = TERMINAL.fullmatch(output)
            assert match and int(match.group(2)) == 0
            closed.add(key)
            nodes += int(match.group(1))
            if checker:
                rerun(checker, j, CAP, 0, 1, 0, (p9, p10), output)
        else:
            assert status == '2' and output.startswith('incomplete: node limit')
    done_shards = set()
    shard_nodes = 0
    last_case = LAST_PAIR + (0,)
    if last_case in todo-closed and any((HERE / name).exists() for name in LAST_SHARDS):
        census = (HERE / 'tight-1151-last-census.out').read_text().strip()
        assert TERMINAL.fullmatch(census)
        count = int(TERMINAL.fullmatch(census).group(2))
        assert count == 181
        if checker:
            rerun(checker, 0, 100000, 11, 1000000, 999999, LAST_PAIR, census)
        for name in LAST_SHARDS:
            for line in (HERE / name).read_text().splitlines() if (HERE / name).exists() else []:
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                if status != '0':
                    assert status == '2' and output.startswith('incomplete: node limit')
                    continue
                match = TERMINAL.fullmatch(output)
                assert match and int(match.group(2)) == count
                assert shard in range(4) and shard not in done_shards
                done_shards.add(shard)
                shard_nodes += int(match.group(1))
                if checker:
                    rerun(checker, 0, CAP, 11, 4, shard, LAST_PAIR, output)
        if 1 not in done_shards and (HERE / SUBDIVISION).exists():
            subs = set()
            sub_nodes = 0
            for line in (HERE / SUBDIVISION).read_text().splitlines():
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in (1, 5) and shard not in subs
                if status != '0':
                    assert status == '2' and output.startswith('incomplete: node limit')
                    continue
                match = TERMINAL.fullmatch(output)
                assert match and int(match.group(2)) == count
                subs.add(shard)
                sub_nodes += int(match.group(1))
                if checker:
                    rerun(checker, 0, CAP, 11, 8, shard, LAST_PAIR, output)
            if subs == {1, 5}:
                done_shards.add(1)
                shard_nodes += sub_nodes
        if done_shards == set(range(4)):
            closed.add(last_case)
            nodes += shard_nodes
    return closed, todo-closed, nodes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    args = parser.parse_args()
    closed, open_cases, nodes = check(args.checker)
    print(f'{len(closed)} charge classes excluded in {nodes} replay nodes')
    for key in sorted(open_cases):
        print('remaining', *key)
