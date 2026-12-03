#!/usr/bin/env python3
"""Verify the high charged-leaf deadline and carrier arity certificate."""

import argparse
import hashlib
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 26388279066623
N = 8191
SOURCES = {
    'nonleaf-charge-compatible-incomparable.cpp': '638af408d67b1646310629b62d7c6ba8ac5ae749214197e0d8dfdcd79e158375',
    'leaf-charge-highp26388-carrier.cpp': '02e0dff24c5acb1d33a0af03ede0ee59ef0883418e7cde31dfb96906da9799f7',
    'q1-highp26388-side-tree-menu.py': '0aea1aa1b5ea3f78c37bf77f099366d77ffbaa773d7fb3bf198d8ef4a58b38f6',
    '../nonleaf-charge-compatible-unary.cpp': 'bedc4086853136516a9e809d52d8b0f6b504dcdd3eb949acf612ca9ad5c1dba8',
}
MENU_HASH = '3f19c85d345940cc7b8538e1818531c92a6ad9fb3cae411f26f25b7e00e80ea7'
MENU_30_HASH = 'c5b6042ab931cd4f38a399e8fe2e30d44ee7842c171e5e90a8923a04f598db12'
MENU_FINAL_HASH = {
    28: '7cf90f791e684a3d52ad391df5f3b25373ae1c868ac39d3276de1c598430578b',
    26: 'a00a2c57fd593101a41af468abf447567238c01f4f2799727d92083cb2852bc0',
    24: 'f0002dea8eaa3c21b1b666cda56bd431fea3068369a6d76be7182f7ed5e6dfa6',
}


def check(binary_dir):
    ninth = runpy.run_path(str(HERE.parent / 'audit-ninth-menu.py'))
    _, _, remaining, q_bounds, excluded_comparable = ninth['check'](None)
    assert (P, N) in remaining and (P, N) in excluded_comparable and q_bounds[P, N] == 62
    for name, digest in SOURCES.items():
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
    settings = ninth['required_leaf_settings'](P)
    remaining_bound = q_bounds[P, N]
    visited = []
    for suffix, cap in (('1600k', 1600000), ('deeper-1600k', 1600000), ('final-1900k', 1900000)):
        bands = {}
        for line in (HERE / f'j1-highp26388-q-annuli-{suffix}.out').read_text().splitlines():
            b, lo, hi, status, output = line.split(maxsplit=4)
            bands[int(b), int(lo), int(hi)] = int(status), output
        for (b, lo, hi), result in sorted(bands.items(), reverse=True):
            if result[0] == 2:
                continue
            assert hi == remaining_bound and lo == b+2
            env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                       E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
            ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-incomparable', b, cap, (N,), result, env)
            remaining_bound = lo
            visited.append(b)
    assert visited == [52, 44, 38, 32, 30] and remaining_bound == 32
    menu = subprocess.run([sys.executable, str(HERE / 'q1-highp26388-side-tree-menu.py'), str(remaining_bound)],
                          capture_output=True, check=True).stdout
    assert hashlib.sha256(menu).hexdigest() == MENU_HASH
    menu_by_arity = Counter(len(row.split()) - 2 for row in menu.splitlines() if row.startswith(b'Q '))
    assert menu_by_arity == {1: 3215, 2: 5895, 3: 3775, 4: 903, 5: 44}
    with tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir, 'menu.tsv')
        path.write_bytes(menu)
        env = dict(settings, E11_NONLEAF_POSITIVE_KIND='1', E11_CHARGE_SHAPE='2',
                   E11_NONLEAF_DEADLINE_BITS=str(remaining_bound), E11_CHARGE_SCREEN_PARENTS='1',
                   E11_CARRIER_ARITY_MIN='3', E11_NONSEED_CARRIER_MENU=str(path))
        result = (HERE / 'j1-highp26388-carrier-arity3plus-650k.out').read_text().strip()
        ninth['check_proved'](binary_dir, 'leaf-charge-highp26388-carrier', 114, 650000, (N,), (0, result), env)
        del env['E11_CARRIER_ARITY_MIN']
        env['E11_CARRIER_ARITY'] = '2'
        result = (HERE / 'j1-highp26388-carrier-arity2-1300k.out').read_text().strip()
        ninth['check_proved'](binary_dir, 'leaf-charge-highp26388-carrier', 114, 1300000, (N,), (0, result), env)

        env['E11_CARRIER_ARITY'] = '1'
        n2 = ninth['rows'](HERE / 'j1-highp26388-unary-by-n2-1300k.out', 1)
        assert set(n2) == {(524287,), (2147483647,)}
        for (next_neutral,), result in n2.items():
            ninth['check_proved'](binary_dir, 'leaf-charge-highp26388-carrier', 114, 1300000,
                                 (N, next_neutral), result, env)

    unary_bands = ninth['rows'](HERE / 'j1-highp26388-q-unary-2250k.out', 3)
    assert set(unary_bands) == {(28, 30, 32)}
    for (b, lo, hi), result in sorted(unary_bands.items(), reverse=True):
        assert hi == remaining_bound and lo == b+2
        env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                   E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-unary', b, 2250000, (N,), result, env)
        remaining_bound = lo

    m17_bands = ninth['rows'](HERE / 'j1-highp26388-q-unary-M17-2250k.out', 3)
    deep = ninth['rows'](HERE / 'j1-highp26388-q-unary-M17-deep-2250k.out', 3)
    assert set(deep) == {(22, 24, 26), (20, 22, 24)} and deep[20, 22, 24][0] == 2
    m17_bands[(22, 24, 26)] = deep[22, 24, 26]
    assert set(m17_bands) == {(26, 28, 30), (24, 26, 28), (22, 24, 26)}
    for (b, lo, hi), result in sorted(m17_bands.items(), reverse=True):
        assert hi == remaining_bound and lo == b+2
        env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi),
                   E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P))
        ninth['check_proved'](binary_dir, 'nonleaf-charge-compatible-unary', b, 2250000,
                             (N, 131071), result, env)
        remaining_bound = lo

    menu_30 = subprocess.run([sys.executable, str(HERE / 'q1-highp26388-side-tree-menu.py'), '30'],
                             capture_output=True, check=True).stdout
    assert hashlib.sha256(menu_30).hexdigest() == MENU_30_HASH
    masks = ninth['rows'](HERE / 'j1-highp26388-unary-M17-masks-950k.out', 1)
    assert set(masks) == {(0,), (2,)}
    with tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir, 'menu.tsv')
        path.write_bytes(menu_30)
        for (mask,), status in masks.items():
            env = dict(settings, E11_OPTIONAL_LEAF_CHARGE='1', E11_NONLEAF_POSITIVE_KIND='1', E11_CHARGE_SHAPE='2',
                       E11_NONLEAF_DEADLINE_BITS='30', E11_CHARGE_SCREEN_PARENTS='1', E11_CARRIER_ARITY='1',
                       E11_NONSEED_CARRIER_MENU=str(path), E11_EXCLUDE_M19='1')
            if mask == 0:
                env['E11_EXCLUDE_M31'] = '1'
            suffix = (N, 131071, 2147483647) if mask == 2 else (N, 131071)
            ninth['check_proved'](binary_dir, 'leaf-charge-highp26388-carrier', 114, 950000, suffix, status, env)

    menus = {}
    for b, digest in MENU_FINAL_HASH.items():
        value = subprocess.run([sys.executable, str(HERE / 'q1-highp26388-side-tree-menu.py'), str(b)],
                               capture_output=True, check=True).stdout
        assert hashlib.sha256(value).hexdigest() == digest
        menus[b] = value
    anchor_tool = runpy.run_path(str(HERE.parent / 'audit-carrier-tree.py'))
    counts = anchor_tool['unary_anchors'](menus[remaining_bound])
    assert counts == {11: 154, 19: 139, 23: 43, 31: 49, 47: 15, 127: 5, 383: 14, 8191: 4, 524287: 2}
    high = ninth['rows'](HERE / 'j1-highp26388-unary-M17-anchors-high-950k.out', 1)
    low = ninth['rows'](HERE / 'j1-highp26388-unary-M17-anchors-low-950k.out', 1)
    assert set(high) == {(47,), (127,), (383,), (8191,), (524287,)}
    assert set(low) == {(11,), (19,), (23,), (31,)}
    assert {(a,) for a in counts} == set(high) | set(low)
    with tempfile.TemporaryDirectory() as temp_dir:
        for b, ledger in ((28, high), (26, low)):
            path = Path(temp_dir, f'menu-{b}.tsv')
            path.write_bytes(menus[b])
            for (anchor,), status in ledger.items():
                env = dict(settings, E11_NONLEAF_POSITIVE_KIND='1', E11_CHARGE_SHAPE='2',
                           E11_NONLEAF_DEADLINE_BITS=str(b), E11_CHARGE_SCREEN_PARENTS='1', E11_CARRIER_ARITY='1',
                           E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor),
                           E11_NONSEED_CARRIER_MENU=str(path))
                ninth['check_proved'](binary_dir, 'leaf-charge-highp26388-carrier', 114, 950000,
                                     (N, 131071), status, env)
    return remaining_bound, menu_by_arity, counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    bound, counts, anchors = check(parser.parse_args().checker_dir)
    print(f'p={P}, n={N}: incomparable, q<2^{bound}')
    print('Carrier menu by arity:', dict(sorted(counts.items())))
    print('All arities at least 2 excluded')
    print('Second neutral M19 and M31 excluded; M17 remains')
    print('Third neutral M19 is compulsory')
    print('Unary menu by least atom:', dict(sorted(anchors.items())))
    print(f'p={P}, n={N}: ALL CASES EXCLUDED')
