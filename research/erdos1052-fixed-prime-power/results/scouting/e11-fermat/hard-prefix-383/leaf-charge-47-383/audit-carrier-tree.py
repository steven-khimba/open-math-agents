#!/usr/bin/env python3
"""Check the necessary q-tree menu and the disjoint arity replays."""

import argparse
import hashlib
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {
    'leaf-charge-carrier-arity.cpp': '53d390c4e1c7b0fd3ceeee32664fa610544b5d595a0faa2f87c0da81803598e1',
    'leaf-charge-carrier-unary-anchor.cpp': '8dfb45fe428cf2c199a455bf058eed6842085538ce613b98b02b5be21b7d6ae6',
    'nonleaf-charge-compatible-unary.cpp': 'bedc4086853136516a9e809d52d8b0f6b504dcdd3eb949acf612ca9ad5c1dba8',
    'q1-side-tree-menu.py': '26635317cf88cc5325b9580940b074c508ee909557eb3dac1a6f5ee28e5a29f8',
}
MENU_HASH = '5f427ff52d404acfc8368a3457df7b2ada4a98fdebfb1262ef485aa5dc95b54c'
MENU_BY_ARITY = {1: 1891, 2: 3260, 3: 1957, 4: 395, 5: 21}
UNARY_MENU_HASH = '6c491f3d84eec669d7010701cba65ccf53e79cdeed76bdafac9f3b4383f7c97d'
MENU_BY_ANCHOR = {11: 154, 19: 139, 23: 43, 31: 49, 47: 15, 127: 5, 383: 14, 524287: 2}


def build_menu(bits, expected_hash):
    run = subprocess.run([sys.executable, str(HERE / 'q1-side-tree-menu.py'), str(bits)],
                         capture_output=True, check=True)
    assert hashlib.sha256(run.stdout).hexdigest() == expected_hash
    return run.stdout


def unary_anchors(menu):
    anchors = {}
    counts = Counter()
    for row in menu.splitlines():
        kind, *data = row.split()
        label, *children = map(int, data)
        anchor = min(anchors.get(child, child) for child in children)
        if kind == b'N':
            anchors[label] = anchor
        elif len(children) == 1:
            counts[anchor] += 1
    return counts


def check(binary_dir):
    ninth = runpy.run_path(str(HERE / 'audit-ninth-menu.py'))
    _, _, remaining, q_bounds, excluded_comparable = ninth['check'](None)
    assert (6143, 131071) in remaining and (6143, 131071) in excluded_comparable
    assert q_bounds[6143, 131071] == 30
    for name, digest in SOURCES.items():
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
    original_menu = build_menu(30, MENU_HASH)
    menu_by_arity = Counter(len(row.split()) - 2 for row in original_menu.splitlines() if row.startswith(b'Q '))
    assert menu_by_arity == MENU_BY_ARITY
    assert sum(row.startswith(b'N ') for row in original_menu.splitlines()) + 9 == 6335
    higher = ninth['rows']('j1-q30-carrier-arity-1300k.out', 1)
    lower = ninth['rows']('j1-q30-carrier-arity12-1850k.out', 1)
    assert set(higher) == {(3,), (4,), (5,)} and set(lower) == {(2,)}
    with tempfile.TemporaryDirectory() as temp_dir:
        menu = Path(temp_dir, 'menu.tsv')
        menu.write_bytes(original_menu)
        for (arity,), status in (higher | lower).items():
            env = {
                'E11_OPTIONAL_LEAF_CHARGE': '0',
                'E11_NONLEAF_POSITIVE_KIND': '1',
                'E11_TRACK_PRESCRIBED_CHARGED_LEAF': '6143',
                'E11_CHARGE_SHAPE': '2',
                'E11_NONLEAF_DEADLINE_BITS': '30',
                'E11_CHARGE_SCREEN_PARENTS': '1',
                'E11_CARRIER_ARITY': str(arity),
                'E11_NONSEED_CARRIER_MENU': str(menu),
            }
            cap = 1850000 if arity == 2 else 1300000
            ninth['check_proved'](binary_dir, 'leaf-charge-carrier-arity', 114, cap,
                                  (6143, 131071, 524287), status, env)

    unary_bands = ninth['rows']('j1-q-annulus-unary-n131071-M19-2250k.out', 3)
    unary_bands.update(ninth['rows']('j1-q-annulus-unary-deeper-n131071-M19-2250k.out', 3))
    assert set(unary_bands) == {(26, 28, 30), (24, 26, 28), (22, 24, 26)}
    q_bound = q_bounds[6143, 131071]
    for (bits, lo, hi), status in sorted(unary_bands.items(), reverse=True):
        assert hi == q_bound and lo == bits + 2
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-unary', bits, 2250000,
                             (6143, 131071, 524287), status, {
                                 'E11_OPTIONAL_LEAF_CHARGE': '0',
                                 'E11_REMOVED_NONLEAF_MIN_BITS': str(lo),
                                 'E11_REMOVED_NONLEAF_MAX_BITS': str(hi),
                                 'E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT': '6143',
                             })
        q_bound = lo

    unary_menu = build_menu(q_bound, UNARY_MENU_HASH)
    menu_by_anchor = unary_anchors(unary_menu)
    assert menu_by_anchor == MENU_BY_ANCHOR
    first_anchors = ninth['rows']('j1-q24-carrier-unary-anchors-980k.out', 2)
    last_anchors = ninth['rows']('j1-q24-carrier-unary-single-anchors-980k.out', 1)
    assert set(first_anchors) == {(47, 524287), (31, 31), (23, 23), (19, 19), (11, 11)}
    assert first_anchors[47, 524287][0] == 2
    assert set(last_anchors) == {(47,), (127,), (383,), (524287,)}
    terminal_anchors = {a: status for (a, ceiling), status in first_anchors.items() if a == ceiling}
    terminal_anchors.update({a: status for (a,), status in last_anchors.items()})
    assert set(terminal_anchors) == set(menu_by_anchor)
    with tempfile.TemporaryDirectory() as temp_dir:
        menu = Path(temp_dir, 'menu.tsv')
        menu.write_bytes(unary_menu)
        for anchor, status in terminal_anchors.items():
            env = {
                'E11_OPTIONAL_LEAF_CHARGE': '0',
                'E11_NONLEAF_POSITIVE_KIND': '1',
                'E11_TRACK_PRESCRIBED_CHARGED_LEAF': '6143',
                'E11_CHARGE_SHAPE': '2',
                'E11_NONLEAF_DEADLINE_BITS': str(q_bound),
                'E11_CHARGE_SCREEN_PARENTS': '1',
                'E11_CARRIER_ARITY': '1',
                'E11_CARRIER_MIN_ANCHOR': str(anchor),
                'E11_CARRIER_MAX_ANCHOR': str(anchor),
                'E11_NONSEED_CARRIER_MENU': str(menu),
            }
            ninth['check_proved'](binary_dir, 'leaf-charge-carrier-unary-anchor', 114, 980000,
                                  (6143, 131071, 524287), status, env)
    return menu_by_arity, menu_by_anchor, q_bound


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    menu, anchors, q_bound = check(parser.parse_args().checker_dir)
    print('Carrier menu by arity:', dict(sorted(menu.items())))
    print(f'Unary q<2^{q_bound} menu by least atom:', dict(sorted(anchors.items())))
    print('p=6143, n=131071: ALL CASES EXCLUDED')
