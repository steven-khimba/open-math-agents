#!/usr/bin/env python3
"""Replay prepaid binary carrier panels with M17, M19 and M31 present."""

import argparse
import hashlib
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRESCRIBED = (23, 31, 47, 127, 383, 6143, 8191, 131071, 524287, 2147483647)
BASE_LEAVES = frozenset((11, 19, *PRESCRIBED))
MENU_COUNTS = {11: 30156, 19: 14774, 23: 2922, 31: 1403, 47: 216, 127: 69, 383: 76, 8191: 7}
MENU_HASH = 'f1696c038dd66ab838fa509708ff375717822d33a696ce9b22edc472fba4d6ba'
NODE_LIMIT = 600_000


def candidates(menu):
    neutral = {leaf: (frozenset({leaf}), frozenset({leaf})) for leaf in BASE_LEAVES}
    counts = Counter()
    panels = {47: [], 127: [], 383: [], 8191: []}
    for row in menu.splitlines():
        kind, root, *children = row.split()
        root = int(root)
        descendants = [neutral[int(child)] for child in children]
        vertices = frozenset({root}).union(*(nodes for nodes, _ in descendants))
        leaves = frozenset().union(*(atoms for _, atoms in descendants))
        if kind == 'N':
            neutral[root] = (vertices, leaves)
            continue
        assert kind == 'Q'
        if len(children) != 2 or 6143 in leaves:
            continue
        anchor = min(leaves)
        counts[anchor] += 1
        if anchor in panels:
            assert min(vertices) > 31
            retained = tuple(p for p in PRESCRIBED if p not in vertices)
            assert retained[:2] == (23, 31) and len(retained) >= 4
            assert vertices & BASE_LEAVES == leaves
            assert (root + 1) % 3 == 0 and (root + 1) % 9 != 0
            assert sum((p + 1) % 3 == 0 for p in vertices - leaves) == 1
            panels[anchor].append(tuple(sorted(vertices)))
    assert counts == MENU_COUNTS
    return panels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('binary', type=Path)
    parser.add_argument('anchor', type=int, choices=(47, 127, 383, 8191))
    parser.add_argument('--menu', type=Path, help='Use a byte-identical menu that has already been generated')
    args = parser.parse_args()
    if args.menu:
        menu = args.menu.read_bytes()
    else:
        menu = subprocess.check_output([sys.executable, HERE / 'q1-6143-M17-M19-side-tree-menu.py', '40'])
    assert hashlib.sha256(menu).hexdigest() == MENU_HASH
    trees = candidates(menu.decode())[args.anchor]
    all_closed = True
    for tree in trees:
        prescribed = [str(p) for p in PRESCRIBED if p not in tree]
        env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
        env.update(E11_OPTIONAL_LEAF_CHARGE='0', E11_CHARGE_SCREEN_PARENTS='1',
                   E11_PREPAID_SUBTREE=','.join(map(str, tree)), E11_NONLEAF_POSITIVE_KIND='1')
        result = subprocess.run([args.binary.resolve(), 'e11-fermat', '114', str(NODE_LIMIT), '0', '1', '0', *prescribed],
                                env=env, text=True, capture_output=True)
        closed = result.returncode == 0 and result.stdout.startswith('proved ')
        all_closed &= closed
        print(env['E11_PREPAID_SUBTREE'], result.returncode, result.stdout.strip(), result.stderr.strip(), flush=True)
    return 0 if all_closed else 1


if __name__ == '__main__':
    sys.exit(main())
