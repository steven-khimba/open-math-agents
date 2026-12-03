#!/usr/bin/env python3
"""Verify the carrier shape reductions for p=51539607551."""

import argparse
import hashlib
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 51539607551
N = 8191
SOURCES = {
    'leaf-charge-highp-carrier.cpp': '8a61ad76cae3d381c123d01e47319eb877cf853d0f2ea247200fbb43d31df68c',
    'leaf-charge-highp-carrier34.cpp': '70cc3b25848bc974374c436d80335aa02ce3e8eb497a505b010541656511e7dc',
    '../high-p-26388/nonleaf-charge-compatible-incomparable.cpp': '638af408d67b1646310629b62d7c6ba8ac5ae749214197e0d8dfdcd79e158375',
    '../high-p-26388/q1-highp26388-side-tree-menu.py': '0aea1aa1b5ea3f78c37bf77f099366d77ffbaa773d7fb3bf198d8ef4a58b38f6',
    '../nonleaf-charge-compatible-unary.cpp': 'bedc4086853136516a9e809d52d8b0f6b504dcdd3eb949acf612ca9ad5c1dba8',
}
MENU_HASH = {
    34: 'a808412f69dfa65ebb2699d0ff5fbcb558b444b32474c376853b8f93084c943e',
    32: '3f19c85d345940cc7b8538e1818531c92a6ad9fb3cae411f26f25b7e00e80ea7',
    30: 'c5b6042ab931cd4f38a399e8fe2e30d44ee7842c171e5e90a8923a04f598db12',
    28: '7cf90f791e684a3d52ad391df5f3b25373ae1c868ac39d3276de1c598430578b',
    24: 'f0002dea8eaa3c21b1b666cda56bd431fea3068369a6d76be7182f7ed5e6dfa6',
}


def check(binary_dir):
    ninth = runpy.run_path(str(HERE.parent / 'audit-ninth-menu.py'))
    _, _, remaining, q_bounds, excluded_comparable = ninth['check'](None)
    assert (P, N) in remaining and (P, N) in excluded_comparable and q_bounds[P, N] == 62
    for name, digest in SOURCES.items():
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
    settings = ninth['required_leaf_settings'](P)
    bound = q_bounds[P, N]
    bands = ninth['rows'](HERE / 'j1-highp51539-q-annuli-1800k.out', 3)
    assert tuple(sorted((b for b, _, _ in bands), reverse=True)) == (52, 44, 38, 32, 30)
    for (b, lo, hi), result in sorted(bands.items(), reverse=True):
        assert hi == bound and lo == b+2
        env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                   E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-incomparable', b, 1800000, (N,), result, env)
        bound = lo
    assert bound == 32
    menus = {}
    for b, digest in MENU_HASH.items():
        value = subprocess.run([sys.executable, str(HERE.parent / 'high-p-26388/q1-highp26388-side-tree-menu.py'), str(b)],
                               capture_output=True, check=True).stdout
        assert hashlib.sha256(value).hexdigest() == digest
        menus[b] = value
    menu_by_arity = Counter(len(row.split()) - 2 for row in menus[bound].splitlines() if row.startswith(b'Q '))
    assert menu_by_arity == {1: 3215, 2: 5895, 3: 3775, 4: 903, 5: 44}
    common = dict(settings, E11_NONLEAF_POSITIVE_KIND='1', E11_CHARGE_SHAPE='2', E11_CHARGE_SCREEN_PARENTS='1')
    with tempfile.TemporaryDirectory() as temp_dir:
        menu34 = Path(temp_dir, 'menu34.tsv')
        menu34.write_bytes(menus[34])
        env = dict(common, E11_NONLEAF_DEADLINE_BITS='34', E11_CARRIER_ARITY_MIN='3', E11_NONSEED_CARRIER_MENU=str(menu34))
        result = (HERE / 'j1-highp51539-carrier-arity3plus-650k.out').read_text().strip()
        ninth['check_proved'](binary_dir, 'leaf-charge-highp-carrier34', 114, 650000, (N,), (0, result), env)

        menu32 = Path(temp_dir, 'menu32.tsv')
        menu32.write_bytes(menus[32])
        env = dict(common, E11_NONLEAF_DEADLINE_BITS='32', E11_CARRIER_ARITY='2', E11_NONSEED_CARRIER_MENU=str(menu32))
        result = (HERE / 'j1-highp51539-carrier-arity2-1300k.out').read_text().strip()
        ninth['check_proved'](binary_dir, 'leaf-charge-highp-carrier', 114, 1300000, (N,), (0, result), env)

        env['E11_CARRIER_ARITY'] = '1'
        n2 = ninth['rows'](HERE / 'j1-highp51539-unary-by-n2-1300k.out', 1)
        assert set(n2) == {(524287,), (2147483647,)}
        for (next_neutral,), result in n2.items():
            ninth['check_proved'](binary_dir, 'leaf-charge-highp-carrier', 114, 1300000, (N, next_neutral), result, env)

        menu30 = Path(temp_dir, 'menu30.tsv')
        menu30.write_bytes(menus[30])
        masks = ninth['rows'](HERE / 'j1-highp51539-unary-M17-noM19-950k.out', 1)
        assert set(masks) == {(0,), (2,)}
        for (m,), result in masks.items():
            env = dict(common, E11_NONLEAF_DEADLINE_BITS='30', E11_CARRIER_ARITY='1',
                       E11_NONSEED_CARRIER_MENU=str(menu30), E11_EXCLUDE_M19='1')
            if m == 0:
                env['E11_EXCLUDE_M31'] = '1'
            suffix = (N, 131071, 2147483647) if m == 2 else (N, 131071)
            ninth['check_proved'](binary_dir, 'leaf-charge-highp-carrier', 114, 950000, suffix, result, env)

    unary = ninth['rows'](HERE / 'j1-highp51539-q-unary-2250k.out', 3)
    assert set(unary) == {(28, 30, 32), (26, 28, 30)}
    for (b, lo, hi), result in sorted(unary.items(), reverse=True):
        assert hi == bound and lo == b+2
        env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                   E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-unary', b, 2250000, (N,), result, env)
        bound = lo
    scoped = ninth['rows'](HERE / 'j1-highp51539-q-unary-M19-2250k.out', 3)
    assert set(scoped) == {(24, 26, 28), (22, 24, 26)}
    for (b, lo, hi), result in sorted(scoped.items(), reverse=True):
        assert hi == bound and lo == b+2
        env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                   E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-unary', b, 2250000,
                             (N, 131071, 524287), result, env)
        bound = lo

    anchor_tool = runpy.run_path(str(HERE.parent / 'audit-carrier-tree.py'))
    counts = anchor_tool['unary_anchors'](menus[bound])
    assert counts == {11: 154, 19: 139, 23: 43, 31: 49, 47: 15, 127: 5, 383: 14, 8191: 4, 524287: 2}
    ledger = ninth['rows'](HERE / 'j1-highp51539-unary-M19-anchors-high-1100k.out', 1)
    low = ninth['rows'](HERE / 'j1-highp51539-unary-M19-anchors-low-1100k.out', 1)
    assert not (set(ledger) & set(low))
    ledger.update(low)
    assert {(a,) for a in counts} == set(ledger)
    with tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir, 'menu28.tsv')
        path.write_bytes(menus[28])
        for (anchor,), status in ledger.items():
            env = dict(common, E11_NONLEAF_DEADLINE_BITS='28', E11_CARRIER_ARITY='1',
                       E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor),
                       E11_NONSEED_CARRIER_MENU=str(path))
            ninth['check_proved'](binary_dir, 'leaf-charge-highp-carrier', 114, 1100000,
                                 (N, 131071, 524287), status, env)
    return bound, counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    bound, counts = check(parser.parse_args().checker_dir)
    print(f'p={P}, n={N}: incomparable, q<2^{bound}')
    print('All arities at least 2 excluded')
    print('Second neutral M19 and M31 excluded; M17 remains')
    print('Third neutral M19 is compulsory')
    print('Unary menu by least atom:', dict(sorted(counts.items())))
    print(f'p={P}, n={N}: ALL CASES EXCLUDED')
