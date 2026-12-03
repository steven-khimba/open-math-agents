"""Verify the nested split of the prefix (23, 31, 47, 191, 383)."""

import argparse
import json
from pathlib import Path
import re
from runpy import run_path
import subprocess

ROOT = Path(__file__).parent
PREFIX = (23, 31, 47, 191, 383)
PARTITION = (*PREFIX, 8191, 131071, 524287)
SHARDS, DEPTH, CENSUS, CAP = 12, 15, 10311, 12_000_000
SHARD_PROVED = re.compile(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+')
SHARED = run_path(str(ROOT / 'leaf-prefix-eighth-audit.py'))
menu, replay, PROVED, CAPPED = (SHARED[k] for k in ('menu', 'replay', 'PROVED', 'CAPPED'))


def first_menu():
    for line in (ROOT / 'leaf-prefix-exact-seven.out').read_text().splitlines():
        fields = line.split()
        if tuple(map(int, fields[:5])) == PREFIX:
            assert fields[6] == '0' and PROVED.fullmatch(' '.join(fields[7:]))
            _, candidates = menu(PREFIX, int(fields[5]))
            break
    else:
        raise AssertionError('missing exact-seven projection')
    remaining = set(candidates)
    for name in ('leaf-prefix-eighth-continuations.out', 'leaf-prefix-eighth-retry.out'):
        for line in (ROOT / name).read_text().splitlines():
            fields = line.split()
            if fields[6] == '0' and tuple(map(int, fields[:5])) == PREFIX:
                assert PROVED.fullmatch(' '.join(fields[7:]))
                remaining.remove(int(fields[5]))
    return sorted(remaining)


def scan(executables):
    closed = set()
    projected = {}
    for line in (ROOT / 'leaf-prefix-focused.out').read_text().splitlines():
        record = json.loads(line)
        prefix = tuple(record['prefix'])
        assert len(prefix) > len(PREFIX) and prefix[:len(PREFIX)] == PREFIX
        assert all(a < b for a, b in zip(prefix, prefix[1:]))
        bits, cap, mode = record['bits'], record['cap'], record['mode']
        assert mode in ('eight', 'projection-deep', 'projection-budget', 'erdos-e11-deep-second-parent')
        if record['status'] == 0:
            match = PROVED.fullmatch(record['output'])
            assert match and 0 < int(match[1]) <= cap
            if mode in executables:
                replay(executables[mode], prefix, bits, match[1], record['output'])
            if mode.startswith('projection-'):
                projected[prefix] = min(bits, projected.get(prefix, bits))
            else:
                assert bits in (95, 117)
                closed.add(prefix)
        else:
            match = CAPPED.fullmatch(record['output'])
            assert record['status'] == 2 and match and int(match[1]) == cap + 1
    return closed, projected


def unresolved(prefix, choices, closed, projected):
    if prefix in closed:
        return []
    if choices is None:
        if prefix not in projected:
            return [prefix]
        _, choices = menu(prefix, projected[prefix])
    return [pending for leaf in choices
            for pending in unresolved((*prefix, leaf), None, closed, projected)]


def shard_exclusion(checker):
    seen = set()
    nodes = 0
    for line in (ROOT / 'leaf-prefix-focused-shards.out').read_text().splitlines():
        index, status, output = line.split(maxsplit=2)
        index = int(index)
        assert 0 <= index < SHARDS and index not in seen and status == '0'
        match = SHARD_PROVED.fullmatch(output)
        assert match and int(match[2]) == CENSUS and 0 < int(match[1]) <= CAP
        seen.add(index)
        nodes += int(match[1])
        if checker:
            task = [checker.resolve(), 'e11-fermat', '117', match[1], str(DEPTH),
                    str(SHARDS), str(index), *map(str, PARTITION)]
            result = subprocess.run(task, capture_output=True, text=True, check=True)
            assert result.stdout.strip() == output
    print('focused shards excluded:', len(seen), 'of', SHARDS, 'nodes:', nodes)
    return len(seen) == SHARDS


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', nargs=2, action='append', metavar=('MODE', 'PATH'), default=[])
    args = parser.parse_args()
    executables = {mode: Path(path) for mode, path in args.checker}
    closed, projected = scan(executables)
    if shard_exclusion(executables.get('erdos-e11-deep-second-parent')):
        closed.add(PARTITION)
    remaining = unresolved(PREFIX, first_menu(), closed, projected)
    for prefix in remaining:
        print(*prefix)
    if remaining:
        print('remaining descendants of focused prefix:', len(remaining))
    else:
        print('first-seven prefix excluded:', *PREFIX)
