#!/usr/bin/env python3
"""Verify the disjoint path, charge and subtree exclusions for the last j=1 leaf pair."""

import argparse
import hashlib
import os
import re
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, N, M17, M19, M31 = 6143, 8191, 131071, 524287, 2147483647
BOTH = (P, N, M17, M19)
SOURCES = {
    'nonleaf-charge-compatible-m17': '441d6230c52e97c5fdd0ce8435d222d1fe20b30311f1088448f1600e7eee7985',
    'nonleaf-charge-compatible-m17-m19': '81c3e2ed516f4187159f88b47ed71d496c1cd4ca8bb8189b7f4aa48ddebbdeb6',
    'nonleaf-charge-compatible-m17-m19-m31': '67e17ea7e097a48b8b84fa6ddd43603aa297d4cd213316b2d76dfbb6ded7050f',
    'nonleaf-charge-compatible-comparable-neutral': '3417d212d572e5d65d40e1473d087e2758c0bc36aeb2ba30532941354a6608a8',
    'nonleaf-charge-compatible-unary-neutral': '5b57cbfa240b70ff2afae4a5ecb8fc8968ca67d50aa0e08e0bc79b51ff8d6026',
    'leaf-charge-q6143-carrier': '5cbd114b8bded728212ed6c3e35868891309365d62e1ab36f9353f130a71b6cb',
    'leaf-charge-prepaid-chain': '1b7748a6d3f91a64403999c62b65f5c53d735bcb1d21b2d4c2bfe57180096f80',
    'leaf-charge-prepaid-fork': 'fa151dcdf84ee07e2a1d493fe831da0c0e3a94fd2f2a2636912df2483da1d9d9',
    'leaf-charge-q6143-carrier40-arity-bound': '857221e2ffe2d8627a0148737c195d2dea9edccbc6368dbe14290c7fe4a7803e',
    'leaf-charge-q6143-carrier40': 'bc578f1df1f81d0427ec261c6e55ef5ea3a5e1ae93900cd90fcc5045dfda8b34',
    'leaf-charge-prepaid-subtree': '6f2e600ac9221aee60c375e917656b590bf6312d1d3d1146ccb5a4e1edb9da70',
    'leaf-charge-prepaid-subtree61': '365c6a0d263038dba33f499cc4da31aad44b04773cb5eef92b1451889d92615e',
    'nonleaf-charge-compatible-comparable-neutral31': '3bd1beb638fe39e87a52841ca2c6a81b6b204d041e6a2a5656c19daff786171e',
    'leaf-charge-prepaid-carrier': 'a66e72dcbc5d194fce0e3047ccfcc0fab26d9528d703fcea95b36a63695e3b0f',
    'nonleaf-charge-compatible-unary-anchor': '78642900bcb7dcbc53c52c289188ba9916ee939f50dd617d9fc402e050a085a3',
}
MENU_HASH = {
    ('noM17', 34): '461cb51a31c0b63a5d0751ff1ee2ca826743fb9be1f1b7d0f934c200fbc4d3e7',
    ('noM17', 32): 'e4b2bba7d2ca94b67ef6dcae481db143ce9989767af6411036de4e19a903ca7e',
    ('noM17-noM19', 36): 'fbb4ce0aa9aa7903b19511aacf30f5da0df394ba4570ce5e4d053c1acf54c829',
    ('noM17-noM19', 34): '7125655bbd627b332f510b34c0f770ae46e10ee3aba014230239e9c00fe29aad',
    ('noM17-noM19', 30): 'a038497ff51b6505eda6d17f0206ede4eb0de02a082ea2e73bc359972675a24e',
    ('M17-noM19', 36): 'bc74c3455e10304d83a669f5f73377276f860309936e85cf175ae9a98ce195cf',
    ('M17-noM19', 32): '4d4951650621512e081ab84985eac7fed0826fef95d63a83b3f27be78e193b16',
    ('M17-noM19', 34): '120c4df1fed23b627801fd5e3a82bf6b8e5e8df0900d4bcba1f0b1d0ae9c59b7',
    ('M17-M19-noM31', 34): 'aed61a74dafb6a625653902e5f14d4f9ef4f8dd94e5821681135da486717036f',
    ('M17-M19-noM31', 40): 'bd685902f2c0cd45743231752d5e5587d3c3292620ce590bcc201f3ac4982520',
    ('M17-M19', 38): 'a7c1d408a0623ccd7de09a42600ea0fd1447cd9daa9c246659e6d20b14261df5',
    ('M17-M19', 40): 'f1696c038dd66ab838fa509708ff375717822d33a696ce9b22edc472fba4d6ba',
}
GENERATOR_HASH = {
    'noM17': 'b9f60d691ce0047b942a12684714ece5920a88d961404b9012e78f8e88128694',
    'noM17-noM19': '1dcc30905134154a62cbdd532da1a5fdf039d2fff2feb7975d37a42267037779',
    'M17-noM19': '8dc6f82f90c47928e509f565f6f7418c4b0e82afadf2e76a0ae1456bf86bb041',
    'M17-M19-noM31': '5bc466649e450adfea80226052676c8ec2a17341339ec76b9b3ff4db5072283c',
    'M17-M19': '51692e086cad698428d2832d25260225d8f760cb582f73957c67658d5ab1d791',
}


def check(binary_dir):
    parent = runpy.run_path(str(HERE.parent / 'audit-ninth-menu.py'))
    _, _, remaining, _, _ = parent['check'](None)
    assert (P, N) in remaining
    for name, digest in SOURCES.items():
        assert hashlib.sha256((HERE / f'{name}.cpp').read_bytes()).hexdigest() == digest
    for name, digest in GENERATOR_HASH.items():
        assert hashlib.sha256((HERE / f'q1-6143-{name}-side-tree-menu.py').read_bytes()).hexdigest() == digest
    base = {'E11_OPTIONAL_LEAF_CHARGE': '0'}
    no17 = {'E11_EXCLUDE_M17': '1'}
    no19 = {'E11_EXCLUDE_M19': '1'}
    no31 = {'E11_EXCLUDE_M31': '1'}

    def read(name, count):
        return parent['rows'](HERE / f'j1-q6143-{name}.out', count)

    def final(name):
        return 0, (HERE / f'j1-q6143-{name}.out').read_text().splitlines()[-1]

    def proof(binary, b, cap, suffix, status, env):
        parent['check_proved'](binary_dir, binary, b, cap, suffix, status, dict(base, **env))

    def band(binary, b, cap, suffix, status, hi, env=None):
        proof(binary, b, cap, suffix, status,
              dict(env or {}, E11_REMOVED_NONLEAF_MIN_BITS=str(b+2), E11_REMOVED_NONLEAF_MAX_BITS=str(hi)))
        return b+2

    def ladder(name, binary, cap, suffix, bound, expected, env=None):
        proved = []
        for (b, lo, hi), result in sorted(read(name, 3).items(), reverse=True):
            if result[0] == 2:
                continue
            assert hi == bound and lo == b+2
            bound = band(binary, b, cap, suffix, result, bound, env)
            proved.append(b)
        assert tuple(proved) == expected
        return bound

    stage = read('M17-q-annulus74-1900k', 1)
    assert stage[1,][0] == 2
    a = band('nonleaf-charge-compatible-m17', 74, 1900000, (P, N), stage[0,], 92, no17)
    stage = read('M17-M19-q-annulus74-1900k', 1)
    c = band('nonleaf-charge-compatible-m17-m19', 74, 1900000, (P, N, M17), stage[0,], 92, no19)
    d = band('nonleaf-charge-compatible-m17-m19', 74, 1900000, BOTH, stage[1,], 92)
    a = ladder('noM17-q-annuli-1600k', 'nonleaf-charge-compatible-m17', 1600000,
               (P, N), a, (60, 48, 36), no17)
    a = ladder('noM17-q-annuli-nested-2250k', 'nonleaf-charge-compatible-m17', 2250000,
               (P, N), a, (34, 32), no17)
    c = ladder('M17-noM19-q-annuli-2250k', 'nonleaf-charge-compatible-m17-m19', 2250000,
               (P, N, M17), c, (58, 44, 34), no19)
    d = ladder('M17-M19-q-annuli-2250k', 'nonleaf-charge-compatible-m17-m19-m31', 2250000,
               BOTH, d, (58,))
    stage = read('M17-M19-M31-q-annulus54-2000k', 1)
    absent31 = band('nonleaf-charge-compatible-m17-m19-m31', 54, 2000000, BOTH, stage[0,], d, no31)
    present31 = band('nonleaf-charge-compatible-m17-m19-m31', 54, 2000000, (*BOTH, M31), stage[1,], d)
    absent31 = ladder('M17-M19-M31-0-q-annuli-2250k', 'nonleaf-charge-compatible-m17-m19-m31',
                      2250000, BOTH, absent31, (44,), no31)
    present31 = ladder('M17-M19-M31-1-q-annuli-2250k', 'nonleaf-charge-compatible-m17-m19-m31',
                       2250000, (*BOTH, M31), present31, (44,))
    assert (a, c, absent31, present31) == (34, 36, 46, 46)

    # Complete chronological residue coverage for q>=2^40 in the M31-absent case.
    shards = read('M17-M19-noM31-b38-mod8-even-900k', 1) | read('M17-M19-noM31-b38-mod8-odd-900k', 1)
    subdivision = read('M17-M19-noM31-b38-mod16-950k', 1)
    assert set(shards) == {(m,) for m in range(8)} and shards[1,][0] == 2
    assert set(subdivision) == {(1,), (9,)}
    split_env = dict(base, **no31, E11_REMOVED_NONLEAF_MIN_BITS='40', E11_REMOVED_NONLEAF_MAX_BITS='46')
    census = final('M17-M19-noM31-b38-depth14-census')
    assert census == (0, 'proved nodes=1057 splits=771 max_bits=18')
    verify_split(binary_dir, parent['PREFIX'], BOTH, split_env, 150000, 1000000, 999999, census)
    for (m,), status in shards.items():
        if m != 1:
            verify_split(binary_dir, parent['PREFIX'], BOTH, split_env, 900000, 8, m, status)
    for (m,), status in subdivision.items():
        verify_split(binary_dir, parent['PREFIX'], BOTH, split_env, 950000, 16, m, status)
    absent31 = 40

    with31 = (*BOTH, M31)
    prefix = 'M17-M19-M31-b38-'
    shards = read(prefix + 'mod8-even-900k', 1) | read(prefix + 'mod8-odd-900k', 1)
    subdivision = read(prefix + 'mod16-1250k', 1)
    assert set(shards) == {(m,) for m in range(8)} and shards[1,][0] == 2
    assert set(subdivision) == {(1,), (9,)} and subdivision[1,][0] == 2
    split_env = dict(base, E11_REMOVED_NONLEAF_MIN_BITS='40', E11_REMOVED_NONLEAF_MAX_BITS='46')
    assert final(prefix + 'depth14-census') == census
    verify_split(binary_dir, parent['PREFIX'], with31, split_env, 150000, 1000000, 999999, census)
    for (m,), status in shards.items():
        if m != 1:
            verify_split(binary_dir, parent['PREFIX'], with31, split_env, 900000, 8, m, status)
    verify_split(binary_dir, parent['PREFIX'], with31, split_env, 1250000, 16, 9, subdivision[9,])
    deferred_name = f'j1-q6143-{prefix}mod16-1-deferred'
    deferred_stdout = final(prefix + 'mod16-1-deferred')[1]
    assert deferred_stdout == 'conditional proved nodes=936268 splits=771 max_bits=77 deferred=2'
    deferred_log = (HERE / f'{deferred_name}.log').read_text()
    ordinal_rows = re.findall(r'^ordinal=(\d+) (proved|deferred) nodes=\d+$', deferred_log, re.MULTILINE)
    assert tuple(int(k) for k, _ in ordinal_rows) == tuple(range(1, 771, 16))
    deferred = {int(k) for k, status in ordinal_rows if status == 'deferred'}
    assert deferred == {1, 657}
    if binary_dir:
        result = run_split(binary_dir, parent['PREFIX'], with31,
                           dict(split_env, E11_ORDINAL_NODES='230000', E11_LOG_ORDINALS='1'), 1350000, 14, 16, 1)
        assert result.stdout.strip() == deferred_stdout and result.stderr == deferred_log
    for ordinal, calls in ((1, 5), (657, 49)):
        scoped = dict(split_env, E11_SCOPE_DEPTH='14', E11_SCOPE_ORDINAL=str(ordinal))
        name = f'{prefix}scope{ordinal}-depth17-'
        verify_split(binary_dir, parent['PREFIX'], with31, scoped, 150000, 1000000, 999999,
                     final(name + 'census'), expected_splits=calls, depth=17, scope=771)
        subshards = read(name + 'mod4-800k', 1)
        assert set(subshards) == {(m,) for m in range(4)}
        for (m,), status in subshards.items():
            verify_split(binary_dir, parent['PREFIX'], with31, scoped, 800000, 4, m, status,
                         expected_splits=calls, depth=17, scope=771)
    present31 = 40

    menu_data = {}
    with tempfile.TemporaryDirectory() as temp_dir:
        menu_paths = {}
        for (name, b), digest in MENU_HASH.items():
            value = subprocess.run([sys.executable, str(HERE / f'q1-6143-{name}-side-tree-menu.py'), str(b)],
                                   capture_output=True, check=True).stdout
            assert hashlib.sha256(value).hexdigest() == digest
            path = Path(temp_dir, f'{name}-{b}.tsv')
            path.write_bytes(value)
            menu_paths[name, b] = str(path)
            menu_data[name, b] = value

        def carrier(name, menu, q_bound, shape, suffix, cap, status, extra):
            env = dict(E11_NONLEAF_POSITIVE_KIND='1', E11_TRACK_PRESCRIBED_CHARGED_LEAF=str(P),
                       E11_CHARGE_SHAPE=str(shape), E11_NONLEAF_DEADLINE_BITS=str(q_bound), E11_CHARGE_SCREEN_PARENTS='1',
                       E11_NONSEED_CARRIER_MENU=menu_paths[menu, q_bound], **extra)
            proof('leaf-charge-q6143-carrier', 114, cap, suffix, status, env)

        shape = read('noM17-noM19-shapes-1300k', 1)
        assert shape[2,][0] == 2
        carrier('comparable', 'noM17-noM19', 36, 1, (P, N), 1300000, shape[1,], dict(no17, **no19))
        for arity, name in ((3, 'arity3plus'), (2, 'arity2')):
            setting = {'E11_CARRIER_ARITY_MIN' if arity == 3 else 'E11_CARRIER_ARITY': str(arity)}
            carrier(name, 'noM17-noM19', a, 2, (P, N), 1500000,
                    final(f'noM17-noM19-{name}-1500k'), dict(no17, **no19, **setting))
        a_unary = band('nonleaf-charge-compatible-unary-neutral', 28, 1500000, (P, N),
                       final('noM17-noM19-unary-q-annulus28-1500k'), a,
                       dict(no17, **no19, E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P)))
        assert a_unary == 30
        roots, _ = menu_supports(menu_data['noM17-noM19', a_unary])
        required_anchors = Counter(min(support) for children, support in roots.values()
                                   if P not in support and len(children) == 1)
        unary = read('noM17-noM19-unary-anchors-950k', 1)
        assert set(unary) == {(anchor,) for anchor in required_anchors}
        for (anchor,), result in unary.items():
            carrier('unary', 'noM17-noM19', a_unary, 2, (P, N), 950000, result,
                    dict(no17, **no19, E11_CARRIER_ARITY='1', E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor)))

        shape = read('noM17-M19-shapes-1300k', 1)
        carrier('comparable', 'noM17', a, 1, (P, N, M19), 1300000, shape[1,], no17)
        carrier('incomparable', 'noM17', a, 2, (P, N, M19), 1300000, shape[2,], dict(no17, E11_CARRIER_ARITY_MIN='3'))
        carrier('binary', 'noM17', a, 2, (P, N, M19), 1500000,
                final('noM17-M19-arity2-1500k'), dict(no17, E11_CARRIER_ARITY='2'))
        b_unary = band('nonleaf-charge-compatible-m17', 30, 1800000, (P, N, M19),
                       final('noM17-M19-q-annulus30-1800k'), a, no17)
        assert b_unary == 32
        roots, _ = menu_supports(menu_data['noM17', b_unary])
        required_anchors = Counter(min(support) for children, support in roots.values()
                                   if P not in support and len(children) == 1)
        assert required_anchors == {11: 1630, 19: 989, 23: 297, 31: 181, 47: 38, 127: 12, 383: 46, 8191: 8, 524287: 5}
        unary = read('noM17-M19-unary-anchors-1300k', 1)
        assert set(unary) == {(anchor,) for anchor in required_anchors}
        for (anchor,), result in unary.items():
            carrier('unary', 'noM17', b_unary, 2, (P, N, M19), 1300000, result,
                    dict(no17, E11_CARRIER_ARITY='1', E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor)))

        shape = read('M17-noM19-shapes-1300k', 1)
        assert shape[1,][0] == 2
        carrier('incomparable', 'M17-noM19', c, 2, (P, N, M17), 1300000, shape[2,], dict(no19, E11_CARRIER_ARITY_MIN='3'))
        carrier('binary', 'M17-noM19', c, 2, (P, N, M17), 1500000,
                final('M17-noM19-arity2-1500k'), dict(no19, E11_CARRIER_ARITY='2'))
        c_comparable = band('nonleaf-charge-compatible-comparable-neutral', 30, 2250000, (P, N, M17),
                            final('M17-noM19-comparable-q-annulus30-2250k'), c,
                            dict(no19, E11_REMOVED_NONLEAF_REQUIRED_DESCENDANT=str(P)))
        roots, child_map = menu_supports(menu_data['M17-noM19', c_comparable])
        comparable_anchors = Counter(min(support) for children, support in roots.values() if P in support)
        anchored = read('M17-noM19-comp-anchors-950k', 1)
        assert set(anchored) == {(anchor,) for anchor in comparable_anchors} and anchored[P,][0] == 2
        for (anchor,), status in anchored.items():
            if anchor != P:
                carrier('comparable', 'M17-noM19', c_comparable, 1, (P, N, M17), 950000, status,
                        dict(no19, E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor)))
        left = {q: children for q, (children, support) in roots.items() if min(support) == P and P in support}
        fork = 1207615511
        assert left.pop(fork) == (P, N) and fork+1 == 24*P*N
        chain_rows = {}
        for row in (HERE / 'j1-q6143-M17-noM19-comp-prepaid-650k.out').read_text().splitlines():
            q, chain, rc, output = row.split(maxsplit=3)
            q = int(q)
            order = tuple(map(int, chain.split(',')))
            assert order[0] == P and order[-1] == q
            assert left[q] == (order[-2],)
            assert all(child_map[new][0] == (old,) for old, new in zip(order, order[1:-1]))
            assert q not in chain_rows
            chain_rows[q] = order
            proof('leaf-charge-prepaid-chain', 114, 650000, (N, M17), (int(rc), output),
                  dict(no19, E11_PREPAID_CHAIN=chain))
        assert len(left) == 11 and set(chain_rows) == set(left)
        proof('leaf-charge-prepaid-fork', 114, 650000, (M17,), final('M17-noM19-comp-prepaid-fork-650k'),
              dict(no19, E11_PREPAID_6143_8191_FORK='1'))

        # Both-neutral panel, independent of whether M31 occurs.
        common = dict(E11_NONLEAF_POSITIVE_KIND='1', E11_TRACK_PRESCRIBED_CHARGED_LEAF=str(P),
                      E11_CHARGE_SCREEN_PARENTS='1')
        env = dict(common, E11_CHARGE_SHAPE='2', E11_NONLEAF_DEADLINE_BITS='40', E11_CARRIER_ARITY_MIN='3',
                   E11_CARRIER_SCAN_START_BITS='24', E11_NONSEED_CARRIER_MENU=menu_paths['M17-M19', 40])
        proof('leaf-charge-q6143-carrier40-arity-bound', 114, 1300000, BOTH,
              final('M17-M19-arity3plus-bound-1300k'), env)

        comp_env = dict(no31, E11_REMOVED_NONLEAF_REQUIRED_DESCENDANT=str(P))
        d0 = band('nonleaf-charge-compatible-comparable-neutral31', 36, 2200000, BOTH,
                  final('M17-M19-noM31-comparable36-2200k'), absent31, comp_env)
        d0 = ladder('M17-M19-noM31-comparable-deep-2250k', 'nonleaf-charge-compatible-comparable-neutral31',
                    2250000, BOTH, d0, (34, 32), comp_env)
        assert d0 == 34
        roots, _ = menu_supports(menu_data['M17-M19-noM31', d0])
        comp_anchors = {min(support) for children, support in roots.values() if P in support}
        old = read('M17-M19-noM31-comp-anchors-1300k', 1)
        assert set(old) == {(P,), (383,)} and old[P,][0] == 2
        env = dict(common, **no31, E11_CHARGE_SHAPE='1', E11_NONLEAF_DEADLINE_BITS='40',
                   E11_CARRIER_MIN_ANCHOR='383', E11_CARRIER_MAX_ANCHOR='383',
                   E11_NONSEED_CARRIER_MENU=menu_paths['M17-M19-noM31', 40])
        proof('leaf-charge-q6143-carrier40', 114, 1300000, BOTH, old[383,], env)
        anchors = read('M17-M19-noM31-comp-q34-anchors-1300k', 1)
        assert {(anchor,) for anchor in comp_anchors - {P, 383}} == set(anchors)
        for (anchor,), result in anchors.items():
            carrier('comparable', 'M17-M19-noM31', d0, 1, BOTH, 1300000, result,
                    dict(no31, E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor)))

        def comparable_prepaid(menu, name, declared, root_ranks, omit_m31):
            roots, neutral = menu_supports(menu)
            wide_p_roots = {q for q, (children, support) in roots.items() if min(support) == P and P in support}
            assert len(wide_p_roots) == declared
            terminal_roots = set()
            extra = no31 if omit_m31 else {}
            for row in (HERE / f'j1-q6143-{name}-comp-prepaid-350k.out').read_text().splitlines():
                label, digits, rc, output = row.split(maxsplit=3)
                q = int(label)
                assert q in wide_p_roots and q not in terminal_roots
                child, support = roots[q]
                subtree = sorted(subtree_labels(q, child, neutral))
                assert tuple(map(int, digits.split(','))) == tuple(subtree)
                if q == 36857:
                    assert int(rc) == 2 and child == (P,) and support == {P}
                else:
                    suffix = tuple(x for x in root_ranks if x not in support)
                    proof_from_suffix('leaf-charge-prepaid-subtree', 350000, suffix, (int(rc), output),
                                      dict(base, **extra, E11_PREPAID_SUBTREE=digits), binary_dir)
                terminal_roots.add(q)
            assert terminal_roots == wide_p_roots
            root_env = dict(base, **extra, E11_PREPAID_SUBTREE='6143,36857')
            prefix = f'{name}-comp-q36857-depth14-'
            census = final(prefix + 'census')
            assert census == (0, 'proved nodes=1359 splits=921 max_bits=21')
            binary = 'leaf-charge-prepaid-subtree61'
            verify_split(binary_dir, (), root_ranks, root_env, 150000, 1000000, 999999, census,
                         expected_splits=921, binary=binary, bits=114)
            terminal = read(prefix + 'mod8-even-700k', 1) | read(prefix + 'mod8-odd-700k', 1)
            assert set(terminal) == {(m,) for m in range(8)}
            for (m,), status in terminal.items():
                verify_split(binary_dir, (), root_ranks, root_env, 700000, 8, m, status,
                             expected_splits=921, binary=binary, bits=114)

        ranks = (23, 31, 47, 127, 383, N, M17, M19)
        comparable_prepaid(menu_data['M17-M19-noM31', 40], 'M17-M19-noM31', 31, ranks, True)

        d1 = band('nonleaf-charge-compatible-comparable-neutral31', 36, 2250000, with31,
                  final('M17-M19-M31-comparable36-2250k'), present31,
                  {'E11_REMOVED_NONLEAF_REQUIRED_DESCENDANT': str(P)})
        assert d1 == 38
        roots, _ = menu_supports(menu_data['M17-M19', d1])
        valid = {min(support) for children, support in roots.values() if P in support}
        anchors = read('M17-M19-M31-comp-anchors-1300k', 1)
        assert {(anchor,) for anchor in valid - {P}} == set(anchors)
        for (anchor,), result in anchors.items():
            carrier('comparable', 'M17-M19', d1, 1, with31, 1300000, result,
                    dict(E11_CARRIER_MIN_ANCHOR=str(anchor), E11_CARRIER_MAX_ANCHOR=str(anchor)))
        comparable_prepaid(menu_data['M17-M19', d1], 'M17-M19-M31', 24, (*ranks, M31), False)
    c_unary = band('nonleaf-charge-compatible-unary-neutral', 32, 2250000, (P, N, M17),
                   final('M17-noM19-unary-q-annulus32-2250k'), c,
                   dict(no19, E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT=str(P)))
    return b_unary, c_unary, absent31, present31


def menu_supports(data):
    neutral = {}
    roots = {}
    for row in data.splitlines():
        kind, *label_children = row.split()
        p, *children = map(int, label_children)
        support = frozenset().union(*(neutral.get(x, ((), frozenset({x})))[1] for x in children))
        target = neutral if kind == b'N' else roots
        target[p] = tuple(children), support
    return roots, neutral


def subtree_labels(root, children, neutral):
    return {root}.union(*(subtree_labels(child, neutral.get(child, ((), None))[0], neutral) for child in children))


def proof_from_suffix(binary, cap, suffix, status, env, binary_dir):
    assert status[0] == 0
    match = re.fullmatch(r'proved nodes=(\d+) splits=0 max_bits=\d+', status[1])
    assert match and int(match[1]) <= cap
    if binary_dir:
        result = run_split(binary_dir, (), suffix, env, cap, 0, 1, 0, binary=binary, bits=114)
        assert result.stdout.strip() == status[1]


def run_split(binary_dir, prefix, suffix, env, cap, depth, count, shard,
              binary='nonleaf-charge-compatible-m17-m19-m31', bits=38):
    variables = {name: value for name, value in os.environ.items() if not name.startswith('E11_')}
    variables.update(env)
    command = [str((binary_dir / binary).resolve()), 'e11-fermat',
               *map(str, (bits, cap, depth, count, shard, *prefix, *suffix))]
    return subprocess.run(command, env=variables, text=True, capture_output=True, check=True)


def verify_split(binary_dir, prefix, suffix, env, cap, count, shard, result, expected_splits=771, depth=14, scope=None,
                 binary='nonleaf-charge-compatible-m17-m19-m31', bits=38):
    code, line = result
    tail = f' scope_calls={scope}' if scope is not None else ''
    match = re.fullmatch(rf'proved nodes=(\d+) splits={expected_splits} max_bits=\d+{tail}', line)
    assert code == 0 and match and int(match[1]) <= cap
    if binary_dir:
        replay = run_split(binary_dir, prefix, suffix, env, cap, depth, count, shard, binary=binary, bits=bits)
        assert replay.stdout.strip() == line


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    b, c, d0, d1 = check(parser.parse_args().checker_dir)
    print('No M17 or M19: all cases excluded')
    print(f'M19 without M17: all cases excluded, including the unary q<2^{b} menu')
    print(f'M17 without M19: incomparable unary q<2^{c} remains')
    print(f'M17 and M19: q<2^{d0} without M31, q<2^{d1} with M31')
    print('M17 and M19: all comparable cases and all incomparable arities >=3 are excluded')
