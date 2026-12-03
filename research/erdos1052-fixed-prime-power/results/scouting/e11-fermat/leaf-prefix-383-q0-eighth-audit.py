"""Verify the zero-optional-charge eighth-leaf continuations after 383."""

import argparse
from hashlib import sha256
from math import isqrt
import os
from pathlib import Path
from runpy import run_path
import subprocess


ROOT = Path(__file__).parent
PREFIX = (23, 31, 47, 127, 383)
COMMON = dict(E11_OPTIONAL_LEAF_CHARGE='0', E11_NONLEAF_POSITIVE_KIND='1',
              E11_CHARGE_SCREEN_PARENTS='1')
HASHES = {
    'eight-residue': '430bb53d2f903e2821dc3e49713767853e14aaa20b46a92f843656887c4b6c00',
    'eight-charge-deletion': '04ddd353ca78bd264bbaf34596a35164af06387e6743a393bbd332afdaae0ca2',
    'eight-charge-deletion-capped': 'd740ec194e394b84b8f1fa549d41f98f6dc8c153023901dcfc8e96a17d30ee7c',
    'exact-eight-high': 'e0cbe36ed75dde0c3b00f50fb3f8d98f23bb33e4aacffa7cda2b1e1998a3c5a9',
}
row_result = run_path(str(ROOT / 'leaf-prefix-optional-charge-audit.py'))['row_result']


def mersenne_menu(first_exponent, end_exponent):
    labels = set()
    for exponent in range(first_exponent, end_exponent, 2):
        if any(exponent % d == 0 for d in range(2, isqrt(exponent) + 1)):
            continue
        modulus = 2**exponent - 1
        state = 4
        for _ in range(exponent - 2):
            state = (state**2 - 2) % modulus
        if state == 0:
            labels.add(modulus)
    return labels


def read_passes(file, domain, cap, census=0):
    seen = set()
    passed = {}
    for line in (ROOT / file).read_text().splitlines():
        key, status, output = line.split(maxsplit=2)
        key = int(key)
        assert key in domain and key not in seen
        seen.add(key)
        if row_result(status, output, cap, census) is not None:
            passed[key] = output
    return passed


def check(checker_dir=None):
    for name, digest in HASHES.items():
        assert sha256((ROOT / 'hard-prefix-383' / f'{name}.cpp').read_bytes()).hexdigest() == digest
    assert (ROOT / 'leaf-prefix-383-q0-eighth.out').read_text().strip() == (
        'proved nodes=368397 splits=0 max_bits=58')
    labels = mersenne_menu(9, 59)
    assert labels == {8191, 131071, 524287, 2147483647}
    direct_cap, shape_cap = 3_200_000, 4_300_000
    direct = read_passes('leaf-prefix-383-q0-eighth-continuations.out', labels, direct_cap)
    comparator = read_passes('leaf-prefix-383-q0-eighth131071-ancestries.out', {1, 2}, shape_cap)
    shards = read_passes('leaf-prefix-383-q0-eighth131071-incomparable-shards.out', range(8),
                         shape_cap, 36793)
    closed = set(direct)
    if 1 in comparator and (2 in comparator or len(shards) == 8):
        closed.add(131071)
    ninth_pending = check_ninth(checker_dir)
    if ninth_pending is not None and not ninth_pending:
        closed.add(8191)
    if checker_dir:
        for label, output in direct.items():
            replay(checker_dir, 'eight-residue', (114, direct_cap, 0, 1, 0, *PREFIX, label), output)
        for shape, output in comparator.items():
            replay(checker_dir, 'eight-charge-deletion', (117, shape_cap, 0, 1, 0, *PREFIX, 131071),
                   output, E11_CHARGE_SHAPE=str(shape), E11_CHARGE_DELETION_BITS='55')
        for shard, output in shards.items():
            replay(checker_dir, 'eight-charge-deletion-capped',
                   (117, shape_cap, 15, 8, shard, *PREFIX, 131071), output,
                   E11_CHARGE_SHAPE='2', E11_CHARGE_DELETION_BITS='55', E11_CHARGED_NONLEAF_MAX_BITS='70')
    return labels, closed, len(shards)


def check_ninth(checker_dir):
    projection = (ROOT / 'leaf-prefix-383-q0-ninth8191-projection.out').read_text().strip()
    if not projection:
        return None
    assert row_result('0', projection, 7_500_000, 0) is not None
    if checker_dir:
        replay(checker_dir, 'exact-eight-high', (86, 7_500_000, 0, 1, 0, *PREFIX, 8191), projection)
    labels = mersenne_menu(15, 89)
    assert labels == {131071, 524287, 2147483647, 2305843009213693951}
    pending = {(label, shape) for label in labels for shape in (1, 2)}
    seen = set()
    cap = 3_600_000
    for line in (ROOT / 'leaf-prefix-383-q0-ninth8191-continuations.out').read_text().splitlines():
        label, shape, status, output = line.split(maxsplit=3)
        key = int(label), int(shape)
        assert key in pending and key not in seen
        seen.add(key)
        if row_result(status, output, cap, 0) is not None:
            pending.remove(key)
            if checker_dir:
                replay(checker_dir, 'eight-charge-deletion', (117, cap, 0, 1, 0, *PREFIX, 8191, label),
                       output, E11_CHARGE_SHAPE=shape, E11_CHARGE_DELETION_BITS='68')
    remaining_tenths = check_tenth(checker_dir)
    for label, shape in tuple(pending):
        if label in remaining_tenths and all(p[1] != shape for p in remaining_tenths[label]):
            pending.remove((label, shape))
    return pending


def check_tenth(checker_dir):
    cap = 3_200_000
    all_shapes = {131071: {1, 2}, 524287: {2}}
    projection_cap = 7_500_000
    projections = read_passes('leaf-prefix-383-q0-tenth-projection.out', all_shapes, projection_cap)
    if checker_dir:
        for label, output in projections.items():
            replay(checker_dir, 'exact-eight-high', (86, projection_cap, 0, 1, 0, *PREFIX, 8191, label), output)
    labels = {ninth: mersenne_menu((ninth + 1).bit_length() + 1, 89) for ninth in projections}
    pending = {ninth: {(tenth, shape) for tenth in menu for shape in all_shapes[ninth]}
               for ninth, menu in labels.items()}
    seen = set()
    for line in (ROOT / 'leaf-prefix-383-q0-tenth-continuations.out').read_text().splitlines():
        ninth, tenth, shape, status, output = line.split(maxsplit=4)
        key = int(ninth), int(tenth), int(shape)
        if key[0] not in pending:
            continue
        assert key not in seen and key[1:] in pending[key[0]]
        seen.add(key)
        if row_result(status, output, cap, 0) is not None:
            pending[key[0]].remove(key[1:])
            if checker_dir:
                replay(checker_dir, 'eight-charge-deletion', (117, cap, 0, 1, 0, *PREFIX, 8191, ninth, tenth),
                       output, E11_CHARGE_SHAPE=shape, E11_CHARGE_DELETION_BITS='68')
    return pending


def replay(checker_dir, program, args, expected, **settings):
    env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
    env.update(COMMON, **settings)
    command = [str((checker_dir / program).resolve()), 'e11-fermat', *map(str, args)]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == expected


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    labels, closed, shards = check(parser.parse_args().checker_dir)
    print(f'Eighth leaf 131071, incomparable charges: {shards} of 8 shards closed')
    print('Excluded eighth leaves:', *sorted(closed))
    print('Remaining eighth leaves:', *sorted(labels - closed))
    ninth_pending = check_ninth(None)
    if ninth_pending is None:
        print('The full-charge ninth-leaf projection is pending')
    else:
        print('Remaining ninth-leaf and shape pairs after 8191:', sorted(ninth_pending))
    for ninth, pending in check_tenth(None).items():
        print(f'Remaining tenth-leaf and shape pairs after {ninth}:', sorted(pending))
