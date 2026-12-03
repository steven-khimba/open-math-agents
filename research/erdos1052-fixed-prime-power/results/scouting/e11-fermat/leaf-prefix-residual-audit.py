"""Combine the checked ledgers and list the remaining first-seven prefixes."""

from ast import literal_eval
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).parent
SHARD_LEDGERS = {
    (23, 31, 47, 71, 127): 'leaf-prefix-shards-47-71-127.out',
    (31, 47, 127, 383, 6143): 'leaf-prefix-shards-31-47-127-383-6143.out',
    (31, 47, 127, 383, 8191): 'leaf-prefix-shards-31-47-127-383-8191.out',
}


def run(script, *args, env=None):
    return subprocess.check_output([sys.executable, script, *args], cwd=ROOT, env=env,
                                   text=True).splitlines()


def options_from_menu():
    options = set()
    for line in (ROOT / 'leaf-prefix-seventh-menu.out').read_text().splitlines()[:-1]:
        fields = line.split()
        prefix = tuple(map(int, fields[:4]))
        choices = list(map(int, fields[11:]))
        assert len(choices) == int(fields[10])
        options.update((*prefix, p) for p in choices)
    return options


def audit():
    continuations = (
        'leaf-prefix-seventh-continuations.out', 'leaf-prefix-seventh-retry-1600k.out',
        'leaf-prefix-seventh-retry-2200k.out',
    )
    audit_output = run('leaf-prefix-seventh-audit.py', '--continuations', continuations[0],
                       '--retry', continuations[1], '1600000', '--retry', continuations[2], '2200000')
    saved_menu = (ROOT / 'leaf-prefix-seventh-menu.out').read_text().splitlines()
    assert audit_output[:len(saved_menu)] == saved_menu
    left = options_from_menu()
    for ledger in continuations:
        for line in (ROOT / ledger).read_text().splitlines():
            fields = line.split()
            if fields[5] == '0':
                left.remove(tuple(map(int, fields[:5])))
    parent = (31, 47, 127, 191)
    output = run('leaf-prefix-event-shard-audit.py', 'leaf-prefix-event-shards-31-47-127-191.out',
                 '--prefix', *map(str, parent))
    assert 'Prefix 31 47 127 191 excluded' in output
    left = {row for row in left if row[:4] != parent}
    for script in ('leaf-prefix-eighth-audit.py', 'leaf-prefix-focused-audit.py',
                   'leaf-prefix-optional-charge-audit.py'):
        for line in run(script):
            if line.startswith('first-seven prefix excluded:'):
                left.remove(tuple(map(int, line.split()[3:])))
    for row, ledger in SHARD_LEDGERS.items():
        output = run('leaf-prefix-event-shard-audit.py', ledger, '--prefix', *map(str, row))
        if 'Prefix ' + ' '.join(map(str, row)) + ' excluded' in output:
            left.remove(row)
    previous = (23, 31, 127, 383)
    exact = run('hard-prefix-383/audit-nested.py', env=dict(os.environ, PYTHONPATH='../../cyclotomic'))
    head, rest = exact[-1].split(' remaining ')
    assert tuple(map(int, head.split()[:4])) == previous
    still_open = {(*previous, label) for label in literal_eval(rest)}
    assert still_open <= left
    left = {row for row in left if row[:4] != previous} | still_open
    return left


if __name__ == '__main__':
    remaining = audit()
    for case in sorted(remaining):
        print(*case)
    print(len(remaining), 'first-seven cases across', len({row[:4] for row in remaining}), 'first-six prefixes')
