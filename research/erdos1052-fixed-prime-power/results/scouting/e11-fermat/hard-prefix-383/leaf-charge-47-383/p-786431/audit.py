#!/usr/bin/env python3
"""Check the p=786431 neutral and carrier shape reductions."""

import argparse
import hashlib
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 786431
N = 8191
SOURCES = {
    'nonleaf-charge-compatible-comparable.cpp': '759be7e2b6696e5fbf525d1d15d3f3e6b5c52d7cd9ce921e5e60b45ab613516a',
    'leaf-charge-q786-carrier.cpp': '2cef2963d6ead452bdd393300c4913636e6fcdbf5e0cd03d4c8ef2f5c60f4091',
    'q1-786431-M19-side-tree-menu.py': '95893f7372b90ff57ea43d354cdf7e6c4eeb00fe0b8bfd5ebbb98097c81959fa',
    'q1-786431-side-tree-menu.py': '9e71c4390fe9edebf7c5bb122f768d97e055757948099e78f0ddb71280eff46f',
    '../high-p-26388/q1-highp26388-side-tree-menu.py': '0aea1aa1b5ea3f78c37bf77f099366d77ffbaa773d7fb3bf198d8ef4a58b38f6',
    '../high-p-26388/nonleaf-charge-compatible-incomparable.cpp': '638af408d67b1646310629b62d7c6ba8ac5ae749214197e0d8dfdcd79e158375',
    '../nonleaf-charge-compatible-full-state.cpp': 'f10899d161f482e41dd7cadd9478818c88f321087c1a11c469b98173263c005e',
    '../nonleaf-charge-compatible-unary.cpp': 'bedc4086853136516a9e809d52d8b0f6b504dcdd3eb949acf612ca9ad5c1dba8',
}
MENUS = {
    ('q1-786431-M19-side-tree-menu.py', 34): '7608c369fc8a2344bfa421b0ae79df6d97f8d5dfeb0ca53b86afb8a4df25d41f',
    ('q1-786431-side-tree-menu.py', 34): '05c73321e0059b8a3264ec009f43b888b9dc61f9ecc2968e39d52982ee520704',
    ('../high-p-26388/q1-highp26388-side-tree-menu.py', 34): 'a808412f69dfa65ebb2699d0ff5fbcb558b444b32474c376853b8f93084c943e',
    ('../high-p-26388/q1-highp26388-side-tree-menu.py', 32): '3f19c85d345940cc7b8538e1818531c92a6ad9fb3cae411f26f25b7e00e80ea7',
    ('../high-p-26388/q1-highp26388-side-tree-menu.py', 30): 'c5b6042ab931cd4f38a399e8fe2e30d44ee7842c171e5e90a8923a04f598db12',
}


def check(binary_dir):
    parent = runpy.run_path(str(HERE.parent / 'audit-ninth-menu.py'))
    _, _, remaining, q_bounds, excluded = parent['check'](None)
    assert (P, N) in remaining and (P, N) not in excluded and q_bounds[P, N] == 66
    for name, digest in SOURCES.items():
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
    settings = parent['required_leaf_settings'](P)

    def prove(binary, bits, cap, suffix, status, env):
        parent['check_proved'](binary_dir, binary, bits, cap, suffix, status, env)

    def read(name, count):
        return parent['rows'](HERE / name, count)

    def final(name):
        return 0, (HERE / name).read_text().splitlines()[-1]

    def ladder(name, binary, old_bound, bits_expected, cap, suffix, extra):
        bound = old_bound
        successful = []
        for (b, lo, hi), result in sorted(read(name, 3).items(), reverse=True):
            if result[0] == 2:
                continue
            assert hi == bound and lo == b+2
            env = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi), **extra)
            prove(binary, b, cap, suffix, result, env)
            bound = lo
            successful.append(b)
        assert tuple(successful) == bits_expected
        return bound

    broad = ladder('j1-q786-q-annuli-1800k.out', 'nonleaf-charge-compatible-full-state', 66,
                   (52, 44, 38), 1800000, (N,), {})
    assert broad == 40
    restore = dict(settings, E11_REMOVED_NONLEAF_MIN_BITS='34', E11_REMOVED_NONLEAF_MAX_BITS=str(broad))
    prove('nonleaf-charge-compatible-comparable', 32, 1900000, (N,),
          final('j1-q786-q-comparable32-1900k.out'), dict(restore, E11_REMOVED_NONLEAF_REQUIRED_DESCENDANT=str(P)))
    n2 = read('j1-q786-q-annuli-n2-b32-1900k.out', 1)
    assert set(n2) == {(524287,), (131071,)} and n2[131071,][0] == 2
    prove('nonleaf-charge-compatible-full-state', 32, 1900000, (N, 524287), n2[524287,], restore)
    bound = ladder('j1-q786-q-incomparable-M17-2250k.out', 'nonleaf-charge-compatible-incomparable', broad,
                   (34, 32, 30), 2250000, (N, 131071), {'E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT': str(P)})
    assert bound == 32
    common = dict(settings, E11_NONLEAF_POSITIVE_KIND='1', E11_CHARGE_SCREEN_PARENTS='1')
    with tempfile.TemporaryDirectory() as temp_dir:
        menu_paths = {}
        for (name, b), digest in MENUS.items():
            data = subprocess.run([sys.executable, str(HERE / name), str(b)], capture_output=True, check=True).stdout
            assert hashlib.sha256(data).hexdigest() == digest
            path = Path(temp_dir, f'menu-{len(menu_paths)}.tsv')
            path.write_bytes(data)
            menu_paths[name, b] = str(path)
        second19 = read('j1-q786-M19-shapes-1100k.out', 1)
        assert set(second19) == {(1,), (2,)}
        for (shape,), status in second19.items():
            env = dict(common, E11_CHARGE_SHAPE=str(shape), E11_NONLEAF_DEADLINE_BITS='34',
                       E11_NONSEED_CARRIER_MENU=menu_paths['q1-786431-M19-side-tree-menu.py', 34])
            prove('leaf-charge-q786-carrier', 114, 1100000, (N, 524287), status, env)
        env = dict(common, E11_CHARGE_SHAPE='1', E11_NONLEAF_DEADLINE_BITS='34',
                   E11_NONSEED_CARRIER_MENU=menu_paths['q1-786431-side-tree-menu.py', 34])
        prove('leaf-charge-q786-carrier', 114, 1100000, (N, 131071), final('j1-q786-M17-shape1-1100k.out'), env)
        env = dict(common, E11_CHARGE_SHAPE='2')
        for b, caps, extra, name in (
            (34, 650000, {'E11_CARRIER_ARITY_MIN': '3'}, 'j1-q786-M17-arity3plus-650k.out'),
            (32, 1300000, {'E11_CARRIER_ARITY': '2'}, 'j1-q786-M17-arity2-1300k.out'),
        ):
            prove('leaf-charge-q786-carrier', 114, caps, (N, 131071), final(name),
                  dict(env, E11_NONLEAF_DEADLINE_BITS=str(b),
                       E11_NONSEED_CARRIER_MENU=menu_paths['../high-p-26388/q1-highp26388-side-tree-menu.py', b], **extra))
        prove('leaf-charge-q786-carrier', 114, 1300000, (N, 131071),
              final('j1-q786-M17-unary-noM19-1300k.out'),
              dict(env, E11_NONLEAF_DEADLINE_BITS='32', E11_CARRIER_ARITY='1', E11_EXCLUDE_M19='1',
                   E11_NONSEED_CARRIER_MENU=menu_paths['../high-p-26388/q1-highp26388-side-tree-menu.py', 32]))
        menu30 = menu_paths['../high-p-26388/q1-highp26388-side-tree-menu.py', 30]
        anchor_tool = runpy.run_path(str(HERE.parent / 'audit-carrier-tree.py'))
        counts = anchor_tool['unary_anchors'](Path(menu30).read_bytes())
        assert counts == {11: 904, 19: 620, 23: 183, 31: 130, 47: 29, 127: 8, 383: 35, 8191: 6, 131071: 4, 524287: 4}
        high_anchors = read('j1-q786-M19-anchors-high-1150k.out', 1)
        low_anchors = read('j1-q786-M19-anchors-low-1150k.out', 1)
        assert not (set(high_anchors) & set(low_anchors))
        anchors = high_anchors | low_anchors | {(131071,): final('j1-q786-M19-anchor131071-1150k.out')}
        assert {(a,) for a in counts} == set(anchors)
        for (anchor,), result in anchors.items():
            prove('leaf-charge-q786-carrier', 114, 1150000, (N, 131071, 524287), result,
                  dict(env, E11_NONLEAF_DEADLINE_BITS='30', E11_CARRIER_ARITY='1',
                       E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor),
                       E11_NONSEED_CARRIER_MENU=menu30))
    bound = ladder('j1-q786-q-unary-M17-2250k.out', 'nonleaf-charge-compatible-unary', bound,
                   (28,), 2250000, (N, 131071), {'E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT': str(P)})
    assert bound == 30
    return bound, counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    bound, counts = check(parser.parse_args().checker_dir)
    print('p=786431, n=8191: second neutral M19 excluded in both shapes')
    print('Second neutral M17: comparable case excluded')
    print(f'Remaining incomparable q<2^{bound} must be unary')
    print('Third neutral M19 is compulsory')
    print('Unary menu by least atom:', dict(sorted(counts.items())))
    print('p=786431, n=8191: ALL CASES EXCLUDED')
