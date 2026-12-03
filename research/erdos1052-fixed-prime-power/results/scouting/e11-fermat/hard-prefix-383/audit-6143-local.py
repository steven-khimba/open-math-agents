"""Audit the two-level frontier under an incomparable-charge depth-fourteen call."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).parent
SOURCES = {
    20: ('eight-charge-shape-strong.cpp', '7769c2ef3112f543f42a2302030db16b1ed9dd985cda93d005ca3468da675f23'),
    38: ('eight-marked.cpp', 'c51ed2a9306636c6c1743921c48d0ddc1fc11090e4b4f2ebead85e843a5848a7'),
    1059: ('eight-marked.cpp', 'c51ed2a9306636c6c1743921c48d0ddc1fc11090e4b4f2ebead85e843a5848a7'),
}


def run(checker, ordinal, cap, count, shard, local_cap=0, skip=None):
    env = dict(os.environ, E11_OPTIONAL_LEAF_CHARGE='0', E11_NONLEAF_POSITIVE_KIND='1',
               E11_CHARGE_SCREEN_PARENTS='1', E11_CHARGE_SHAPE='2', E11_SCOPE_DEPTH='14',
               E11_SCOPE_ORDINAL=str(ordinal))
    if local_cap:
        env.update(E11_ORDINAL_NODES=str(local_cap), E11_LOG_ORDINALS='1')
    if skip:
        env['E11_SKIP_PROVED_ORDINALS'] = str(skip.resolve())
    command = [str(checker.resolve()), 'e11-fermat', '114', *map(str, (cap, 20, count, shard, 23, 31, 127, 383, 6143, 8191))]
    return subprocess.run(command, env=env, text=True, capture_output=True, check=False)


def check(ordinal, checker=None):
    source, sha = SOURCES[ordinal]
    assert hashlib.sha256((HERE / source).read_bytes()).hexdigest() == sha
    stem = HERE / f'6143-8191-q0-{ordinal}-shape2'
    census = Path(str(stem)+'-census.out').read_text().strip()
    match = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+ scope_calls=3876', census)
    ancestors, count = map(int, match.groups())
    if checker:
        assert run(checker, ordinal, 100000, 1000000, 999999).stdout.strip() == census
    records = {}
    complete_census = False
    total_nodes = 0
    phases = [(Path(str(stem)+'-local'), 2_300_000, None)]
    resume = Path(str(stem)+'-local-resume1')
    if Path(str(resume)+'.out').exists():
        phases.append((resume, 1_800_000, Path(str(resume)+'.skip')))
    for phase, cap, skip in phases:
        terminal = Path(str(phase)+'.out').read_text().strip()
        if not terminal:
            continue
        skipped = set(map(int, skip.read_text().split())) if skip else set()
        assert skipped == set(records)
        finished = re.fullmatch(r'(?:conditional )?proved nodes=(\d+) splits=(\d+) max_bits=\d+(?: deferred=(\d+))? scope_calls=3876', terminal)
        incomplete = re.fullmatch(r'incomplete: node limit nodes=(\d+) splits=(\d+) max_bits=\d+', terminal)
        assert finished or incomplete
        nodes, splits = map(int, (finished or incomplete).groups()[:2])
        total_nodes += nodes
        lines = Path(str(phase)+'.log').read_text().strip()
        batch = {}
        for line in lines.splitlines():
            if line.startswith('nodes='):
                continue
            inner, state, value = re.fullmatch(r'ordinal=(\d+) (proved|deferred) nodes=(\d+)', line).groups()
            inner = int(inner)
            assert inner not in skipped and inner not in batch and inner < splits
            batch[inner] = (state, int(value))
        if finished:
            assert splits == count and set(batch) == set(range(count))-skipped
            assert sum(value for _, value in batch.values()) + ancestors == nodes
            assert sum(state == 'deferred' for state, _ in batch.values()) == int(finished.group(3) or 0)
            complete_census = True
        else:
            assert nodes == cap+1 and splits <= count
        records.update(batch)
        if checker:
            first = run(checker, ordinal, cap, 1, 0, 200000, skip)
            assert first.stdout.strip() == terminal and first.stderr.strip() == lines
    closed = {inner for inner, (state, _) in records.items() if state == 'proved'}
    deferred = {inner for inner, (state, _) in records.items() if state == 'deferred'}
    for path in sorted(HERE.glob(f'{stem.name}-local-retry-*.out')):
        cap = int(path.stem.split('-')[-1])
        for line in path.read_text().splitlines():
            inner, status, output = line.split(maxsplit=2)
            inner = int(inner)
            assert inner in deferred and inner not in closed
            terminal_call = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+ scope_calls=3876', output)
            if status != '0':
                assert status == '2' and output.startswith('incomplete: node limit')
                continue
            assert terminal_call and int(terminal_call.group(2)) == count
            if checker:
                assert run(checker, ordinal, cap, 1000000, inner).stdout.strip() == output
            closed.add(inner)
            total_nodes += int(terminal_call.group(1))
    return complete_census and len(closed) == count, sorted(set(range(count))-closed), total_nodes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ordinal', type=int, choices=SOURCES)
    parser.add_argument('--checker', type=Path)
    args = parser.parse_args()
    complete, remain, nodes = check(args.ordinal, args.checker)
    print(args.ordinal, 'closed' if complete else 'open', 'remaining', len(remain), 'nodes', nodes)
    if len(remain) <= 100:
        print(*remain)
