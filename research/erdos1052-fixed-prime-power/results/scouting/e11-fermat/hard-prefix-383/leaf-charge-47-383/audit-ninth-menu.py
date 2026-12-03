#!/usr/bin/env python3
"""Check the projected eighth-leaf gap and first neutral menu."""

import argparse
import hashlib
import os
import re
import runpy
import subprocess
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIX = (23, 31, 47, 127, 383)
CHARGED = (6143, 786431, 51539607551, 824633720831, 26388279066623)
NEUTRAL = (8191, 131071, 524287, 2147483647, 2305843009213693951)
PROVED = re.compile(r'proved nodes=(\d+) splits=0 max_bits=\d+')
SOURCES = {
    'projection-budget': (HERE / 'projection-budget.cpp', '06e27c1cdd17eaca3afc3e1c5c43c179e21c8600404bd996e905be50e89b932c'),
    'eight-tight': (HERE.parent / 'eight-tight.cpp', 'afb0f3b4bb4f042ac296ba53e1914c867450910d37128193ebed4bdf9b0d0274'),
    'leaf-charge-fixed': (HERE / 'leaf-charge-fixed.cpp', '3d01dbdb1f3012468f216eaef151b1f461f6d6bb2c2b5de6de9255a1a0527d54'),
    'nonleaf-charge-projection': (HERE / 'nonleaf-charge-projection.cpp', '0968273ebf3332bd7ae55529f1583290fa9f85bee04b3395a0daddde85188c20'),
    'leaf-charge-prescribed-shape': (HERE / 'leaf-charge-prescribed-shape.cpp', '52e7f4519f752019e5a5c738e43ae82c5e0b241c1aa32efeb54e926d88ad7175'),
    'leaf-charge-prescribed-neutral': (HERE / 'leaf-charge-prescribed-neutral.cpp', '27dc6b34f9850bfe0759a3f6c558af64c94006866cf7c0c19cf761e06efdc5e0'),
    'nonleaf-charge-compatible-full-state': (HERE / 'nonleaf-charge-compatible-full-state.cpp', 'f10899d161f482e41dd7cadd9478818c88f321087c1a11c469b98173263c005e'),
}


def rows(name, key_length):
    data = {}
    for line in (HERE / name).read_text().splitlines():
        parts = line.split(maxsplit=key_length + 1)
        key = tuple(map(int, parts[:key_length]))
        assert key not in data
        data[key] = int(parts[key_length]), parts[-1]
    return data


def check_proved(binary_dir, binary, bits, cap, suffix, status, settings=None):
    code, line = status
    assert code == 0
    match = PROVED.fullmatch(line)
    assert match and int(match[1]) <= cap
    if binary_dir:
        env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
        env.update(settings or {})
        command = [str((binary_dir / binary).resolve()), 'e11-fermat', *map(str, (bits, cap, 0, 1, 0, *PREFIX, *suffix))]
        replay = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
        assert replay.stdout.strip() == line


def required_leaf_settings(p):
    return {
        'E11_OPTIONAL_LEAF_CHARGE': '1',
        'E11_CHARGED_LEAF': str(p),
        'E11_LEAF_DEADLINE_BITS': '45',
    }


def check(binary_dir):
    for path, digest in SOURCES.values():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    charge_audit = runpy.run_path(str(HERE / 'audit-leaf-charge.py'))
    p_menu, *closed = charge_audit['check']()
    assert tuple(sorted(p_menu)) == CHARGED and all(closed)
    screen = charge_audit['allowed_label']
    assert tuple(2**b - 1 for b in range(9, 62) if screen(2**b - 1)) == NEUTRAL
    projection_rows = rows('projected-other-exact-eight-b62.out', 1)
    assert set(projection_rows) == {(p,) for p in CHARGED[1:]}
    first_projection = (HERE / 'projected-exact-eight-6143-b62.out').read_text().strip()
    check_proved(binary_dir, 'projection-budget', 62, 1200000, CHARGED[:1], (0, first_projection))
    for key, status in projection_rows.items():
        check_proved(binary_dir, 'projection-budget', 62, 750000, key, status)
    completed = set()
    settings = {'E11_OPTIONAL_LEAF_CHARGE': '0'}
    first = rows('fixed6143-ninth-1100k.out', 1)
    assert set(first) == {(n,) for n in NEUTRAL}
    for n in NEUTRAL[2:]:
        check_proved(binary_dir, 'eight-tight', 114, 1100000, (6143, n), first[n,], settings)
        completed.add((6143, n))
    assert all(first[n,][0] == 2 for n in NEUTRAL[:2])
    late = rows('fixed-late-neutral-650k.out', 2)
    assert set(late) == set(product(CHARGED[1:], NEUTRAL[3:]))
    for (p, n), status in late.items():
        assert not any(n < between < p for between in NEUTRAL)
        check_proved(binary_dir, 'eight-tight', 114, 650000, tuple(sorted((p, n))), status, settings)
        completed.add((p, n))
    middle = rows('fixed-first-neutral524287-rest-750k.out', 2)
    required_middle = set()
    n = 524287
    for p in CHARGED[1:]:
        between = tuple(m for m in NEUTRAL if n < m < p)
        assert len(between) <= 1
        keys = [(p, 0), *((p, m) for m in between)]
        for key in keys:
            suffix = (n, key[1], p) if key[1] else (n, p)
            check_proved(binary_dir, 'eight-tight', 114, 750000, suffix, middle[key], settings)
        required_middle.update(keys)
        completed.add((p, n))
    assert set(middle) == required_middle
    late_count = len(completed)
    assert set(product(CHARGED, NEUTRAL)) - completed == set(product(CHARGED, NEUTRAL[:2]))

    pending = rows('j1-required-first-neutral-750k.out', 2)
    assert set(pending) == set(product(NEUTRAL[:2], CHARGED[1:]))
    for (n, p), status in pending.items():
        assert n < p < 2**45
        if n == 8191:
            assert status[0] == 2
            continue
        check_proved(binary_dir, 'leaf-charge-fixed', 114, 750000, (n,), status,
                     dict(required_leaf_settings(p), E11_NONLEAF_POSITIVE_KIND='1'))
        completed.add((p, n))

    remaining = set(product(CHARGED, NEUTRAL)) - completed
    assert remaining == {(p, 8191) for p in CHARGED} | {(6143, 131071)}
    ordered = rows('j1-786431-n8191-ordered-650k.out', 1)
    assert set(ordered) == {(m,) for m in range(4)} and all(ordered[m,][0] == 2 for m in range(1, 4))
    check_proved(binary_dir, 'eight-tight', 114, 650000, (8191, 786431), ordered[0,], settings)
    no_second_neutral = rows('j1-high-p-no-second-neutral-650k.out', 1)
    assert set(no_second_neutral) == {(p,) for p in CHARGED[2:]}
    for (p,), status in no_second_neutral.items():
        assert 2147483647 < p < 2305843009213693951
        check_proved(binary_dir, 'eight-tight', 114, 650000, (8191, p), status, settings)

    deadlines = rows('j1-q-projection-n8191-b64-850k.out', 1)
    assert set(deadlines) == {(p,) for p in CHARGED[1:]}
    deadline_qualified = (51539607551, 26388279066623)
    for (p,), status in deadlines.items():
        if p in deadline_qualified:
            check_proved(binary_dir, 'nonleaf-charge-projection', 64, 850000, (8191,), status,
                         required_leaf_settings(p))
        else:
            assert status[0] == 1
    b62 = rows('j1-q-projection-n8191-b62-800k.out', 1)
    assert set(b62) == {(p,) for p in deadline_qualified} and b62[51539607551,][0] == 1
    check_proved(binary_dir, 'nonleaf-charge-projection', 62, 800000, (8191,),
                 b62[26388279066623,], required_leaf_settings(26388279066623))
    nested = rows('j1-q-projection-n8191-nested-800k.out', 2)
    assert set(nested) == {(51539607551, 63), (26388279066623, 61), (786431, 66), (824633720831, 66)}
    assert nested[26388279066623, 61][0] == 1
    q_bounds = {(26388279066623, 8191): 64}
    for (p, b), status in nested.items():
        if b != 61:
            check_proved(binary_dir, 'nonleaf-charge-projection', b, 800000, (8191,), status,
                         required_leaf_settings(p))
            q_bounds[p, 8191] = b + 2
    first_p_deadlines = rows('j1-q-projection-6143-n131071-1000k.out', 1)
    assert set(first_p_deadlines) == {(64,), (66,)} and first_p_deadlines[64,][0] == 1
    check_proved(binary_dir, 'nonleaf-charge-projection', 66, 1000000, (6143, 131071),
                 first_p_deadlines[66,], settings)
    q_bounds[6143, 131071] = 68
    assert set(q_bounds) == remaining - {(6143, 8191)}
    shape_rows = rows('j1-q68-prescribed-shape-1000k.out', 1)
    assert set(shape_rows) == {(1,), (2,)} and shape_rows[2,][0] == 2
    shape_settings = dict(settings,
                          E11_NONLEAF_POSITIVE_KIND='1',
                          E11_TRACK_PRESCRIBED_CHARGED_LEAF='6143',
                          E11_CHARGE_SHAPE='1',
                          E11_NONLEAF_DEADLINE_BITS='68')
    check_proved(binary_dir, 'leaf-charge-prescribed-shape', 114, 1000000, (6143, 131071),
                 shape_rows[1,], shape_settings)
    comparable = {(6143, 131071)}
    for name in ('j1-qsharp-comparable-1300k.out', 'j1-q68-other-comparable-1300k.out'):
        scoped = rows(name, 1)
        for (p,), status in scoped.items():
            if status[0] == 2:
                assert p == 786431
                continue
            screen = dict(required_leaf_settings(p), E11_NONLEAF_POSITIVE_KIND='1',
                          E11_CHARGE_SHAPE='1', E11_NONLEAF_DEADLINE_BITS=str(q_bounds[p, 8191]))
            check_proved(binary_dir, 'leaf-charge-fixed', 114, 1300000, (8191,), status, screen)
            comparable.add((p, 8191))
    assert comparable == {(6143, 131071), *((p, 8191) for p in CHARGED[2:])}

    reinsertion = 'nonleaf-charge-compatible-full-state'
    first_p_restore = {
        (b, b+2, b+4): (0, (HERE / f'j1-q-annulus-plus-full-state{b}-n131071-950k.out').read_text().strip())
        for b in (64, 62)
    }
    first_p_restore.update(rows('j1-q-annulus-plus-full-state-n131071-nested-950k.out', 3))
    first_p_restore.update(rows('j1-q-annulus-plus-full-state-n131071-deep-950k.out', 3))
    tighter_restore = rows('j1-q-annulus-plus-full-state-n131071-tighter-1100k.out', 3)
    first_p_restore.update(tighter_restore)
    deeper_restore = rows('j1-q-annulus-plus-full-state-n131071-deeper-1500k.out', 3)
    first_p_restore.update(deeper_restore)
    ordered_restore = sorted(first_p_restore, reverse=True)
    assert tuple(b for b, _, _ in ordered_restore) == (64, 62, 60, 58, 56, 54, 52, 46, 40, 38, 36, 34, 32)
    for b, lo, hi in ordered_restore:
        assert hi == q_bounds[6143, 131071] and lo == b+2
        cap = 1500000 if (b, lo, hi) in deeper_restore else 1100000 if (b, lo, hi) in tighter_restore else 950000
        check_proved(binary_dir, reinsertion, b, cap, (6143, 131071), first_p_restore[b, lo, hi],
                     dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi)))
        q_bounds[6143, 131071] = lo

    further_restore = rows('j1-q-annulus-plus-full-state-n8191-950k.out', 4)
    assert {p for p, _, _, _ in further_restore} == set(CHARGED[1:])
    for (p, b, lo, hi), status in further_restore.items():
        assert hi == q_bounds[p, 8191] and lo == b+2
        check_proved(binary_dir, reinsertion, b, 950000, (8191,), status,
                     dict(required_leaf_settings(p), E11_REMOVED_NONLEAF_MIN_BITS=str(lo),
                          E11_REMOVED_NONLEAF_MAX_BITS=str(hi)))
        q_bounds[p, 8191] = lo

    next_neutral_masks = rows('j1-q42-neutral-masks-950k.out', 1)
    assert set(next_neutral_masks) == {(m,) for m in range(4)}
    for (m,), status in next_neutral_masks.items():
        if m & 1:
            assert status[0] == 2
            continue
        scoped = dict(shape_settings, E11_CHARGE_SHAPE='2', E11_NONLEAF_DEADLINE_BITS='42',
                      E11_CHARGE_SCREEN_PARENTS='1', E11_EXCLUDE_M19='1')
        if m & 2:
            suffix = (6143, 131071, 2147483647)
        else:
            suffix = (6143, 131071)
            scoped['E11_EXCLUDE_M31'] = '1'
        check_proved(binary_dir, 'leaf-charge-prescribed-neutral', 114, 950000, suffix, status, scoped)
    m19_band30 = (HERE / 'j1-q-annulus-plus-full-state30-n131071-M19-1800k.out').read_text().splitlines()[-1]
    m19_bands = rows('j1-q-annulus-plus-full-state-n131071-M19-1900k.out', 3)
    assert set(m19_bands) == {(28, 30, 32), (26, 28, 30)} and m19_bands[26, 28, 30][0] == 2
    for b, lo, hi, cap, status in ((30, 32, 34, 1800000, (0, m19_band30)),
                                   (28, 30, 32, 1900000, m19_bands[28, 30, 32])):
        assert hi == q_bounds[6143, 131071] and lo == b+2
        check_proved(binary_dir, reinsertion, b, cap, (6143, 131071, 524287), status,
                     dict(settings, E11_REMOVED_NONLEAF_MIN_BITS=str(lo), E11_REMOVED_NONLEAF_MAX_BITS=str(hi)))
        q_bounds[6143, 131071] = lo
    return late_count, len(completed), remaining, q_bounds, comparable


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    late_closed, closed, remaining, q_bounds, comparable = check(parser.parse_args().checker_dir)
    print('Exact projected eighth-leaf gap: 5/5 rows at bit 62')
    print(f'Late first-neutral menu: {late_closed}/25 complete pairs')
    print('First additional neutral leaf:', *sorted({n for _, n in remaining}))
    print(f'All terminal pairs in ledger: {closed}/25')
    print('Structural pairs remaining:', len(remaining))
    print('If p=786431 and n=8191, then M17 or M19 is also a leaf')
    print('If p>786431 and n=8191, then M17, M19 or M31 is also a leaf')
    for (p, n), b in sorted(q_bounds.items()):
        print(f'p={p}, n={n}: q<2^{b}')
    for p, n in sorted(comparable):
        print(f'p={p}, n={n}: comparable shape excluded')
    print('p=6143, n=131071: M19 is a compulsory tenth leaf')
