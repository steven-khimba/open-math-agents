"""Verify the charged-leaf projection and successor bands for seventh leaf 383."""

import argparse
from fractions import Fraction
import hashlib
from math import isqrt
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
for parent in HERE.parents:
    supporting = parent / 'cyclotomic'
    if supporting.is_dir():
        sys.path.insert(0, str(supporting))
        break

from check_e11_fork_threshold import allowed_label
from check_two_pure_ray_gains import is_prime


PREFIX = (23, 31, 47, 127, 383)
HIGH1 = 55340232221128654847
HIGH2 = 108086391056891903
HIGH3 = 226673591177742970257407
SOURCE = {
    'leaf-charge-projection': 'bbb6c2078bd25bcd037b45c2f9e1f90401f45492016460c5b4752c63ee8032f5',
    'leaf-charge-bands': 'd0b08f1fad974b75c9df73e3e6ff7259828758d959faff9dcde0433b0768cad1',
    'leaf-charge-required-band': 'fd38bed9cb93a22fe6ad36f1ea8e0c17dc0851d9d027ceb42f0a47af9ba7bb9c',
    'leaf-charge-suffix-band': 'a086767df7d544a0d7c66f5bde87cae25c7efbe42e723e6e240b1bd89eaa06d0',
    'leaf-charge-incomparable-band': '8dcb6deefa3cfdd4fb05150a3aea2c29c8590adbb00e42796424982a21d64e7f',
    'leaf-charge-double-band': '9c546ae7098da49cb6202fc608113d9d61dbff7be86d35cd9980f8fdb17568c1',
    'leaf-charge-interval-band': '168a07850d0541981375c04f88310311fc157157526a714ed18ef59604345fb2',
}
PROVED = re.compile(r'proved nodes=(\d+) splits=0 max_bits=\d+')


def small_eligible(label, ceiling, max_charge, floor=2):
    candidates = []
    assert ceiling <= 604
    for m in range(floor, ceiling, 2):
        odd = m // (m & -m)
        for _ in range(max_charge):
            if odd % 3 == 0:
                odd //= 3
        if odd != 1 and not (odd >= 11 and is_prime(odd)):
            if not any(odd % p == 0 and odd // p > p and is_prime(p) and is_prime(odd // p)
                       for p in range(11, isqrt(odd) + 1)):
                continue
        if allowed_label(m*label-1):
            candidates.append((m, odd))
    return candidates


def prime_factors(number):
    factors = []
    divisor = 2
    while divisor*divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1
    if number > 1:
        factors.append(number)
    return factors


def side_forest_possible(roots):
    fixed_leaves = {5, 11, 23, 31, 47, 127, 383}
    fixed_core = {7, 17, 67, 83, 331, 661}
    seen = set()
    charge = 0
    todo = [(root, None) for root in roots]
    while todo:
        label, supplier = todo.pop()
        if label in seen or label in fixed_core or (label == 5 and supplier != 19):
            return False
        seen.add(label)
        factors = prime_factors(label+1)
        ordinary = [p for p in factors if p not in (2, 3)]
        spent = factors.count(3)
        if label in fixed_leaves:
            assert not ordinary
        else:
            if not ordinary and (label <= 383 or spent):
                return False
            charge += spent
            if charge > 1:
                return False
        todo.extend((child, label) for child in ordinary)
    return True


def incomparable_multipliers(label, ceiling, floor):
    result = []
    for m in range(floor, ceiling, 2):
        sides = prime_factors(m // (m & -m))
        if any(p < 11 for p in sides) or len(set(sides)) != len(sides):
            continue
        if side_forest_possible(sides) and allowed_label(m*label-1):
            result.append((m, sides))
    return result


def cases(path):
    if not (HERE / path).exists():
        return {}
    rows = {}
    for line in (HERE / path).read_text().splitlines():
        if line.startswith('witness '):
            continue
        first, second, status, output = line.split(maxsplit=3)
        key = (int(first), int(second))
        assert key not in rows
        if status == '0':
            assert PROVED.fullmatch(output)
        else:
            assert status in ('1', '2')
        rows[key] = (status, output)
    return rows


def replay(checker_dir, source, bits, cap, output, **settings):
    file = HERE / f'{source}.cpp'
    if not file.exists() and source == 'leaf-charge-required-band':
        file = HERE.parent / file.name
    assert hashlib.sha256(file.read_bytes()).hexdigest() == SOURCE[source]
    if checker_dir:
        env = {name: value for name, value in os.environ.items() if not name.startswith('E11_')}
        env.update({name: str(value) for name, value in settings.items()})
        cmd = [str((checker_dir / source).resolve()), 'e11-fermat', *map(str, (bits, cap, 0, 1, 0, *PREFIX))]
        check = subprocess.run(cmd, env=env, text=True, capture_output=True, check=True)
        assert check.stdout.strip() == output


def band(checker_dir, source, leaf, multiplier, side, output, exact, suffix=0, incomparable=False):
    settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4 if incomparable else 3,
                    E11_ANNULUS_LEAF=leaf, E11_PATH_MULTIPLIER=multiplier)
    if exact:
        settings['E11_ANNULUS_EXACT_FIRST_PARENT'] = 1
    if side > 1:
        settings['E11_RESERVED_SIDE'] = side
    if suffix:
        settings['E11_SUFFIX_MULTIPLIER'] = suffix
    if incomparable:
        settings['E11_PROJECTED_NONLEAF_DEADLINE_BITS'] = 72
    replay(checker_dir, source, 114, 1000000 if incomparable else 650000, output, **settings)


def check(checker_dir=None):
    first = (HERE / 'projected-charge-bit70.out').read_text().splitlines()[0]
    cost, status, output = first.split(maxsplit=2)
    assert (cost, status) == ('3', '0') and PROVED.fullmatch(output)
    replay(checker_dir, 'leaf-charge-projection', 70, 1600000, output,
           E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=3)
    assert Fraction(1, 2**114)+Fraction(6, 2**73-1) < Fraction(1, 2**70)
    menu = {3*2**s-1 for s in range(1, 92) if 383 < 3*2**s-1 < 2**92 and allowed_label(3*2**s-1)}
    assert len(menu) == 8 and {p for p in menu if p >= 2**72} == {HIGH3}
    assert small_eligible(HIGH1, 256, 1) == [(132, 11), (184, 23)]
    high1 = cases('comparable-high-bands.out')
    assert set(high1) == {(132, 11), (184, 23), (256, 0)} and all(status == '0' for status, _ in high1.values())
    for (m, side), (_, output) in high1.items():
        band(checker_dir, 'leaf-charge-bands', HIGH1, m, side, output, bool(side))
    assert small_eligible(HIGH2, 256, 1) == [(48, 1), (244, 61)]
    assert not small_eligible(48*HIGH2-1, 128, 0)
    assert not small_eligible(HIGH2, 438, 1, floor=256)
    high2 = cases('comparable-high2-bands.out')
    assert high2[(244, 61)][0] == '0'
    band(checker_dir, 'leaf-charge-required-band', HIGH2, 244, 61, high2[(244, 61)][1], True)
    refined = cases('comparable-high2-refined.out')
    assert set(refined) == {(48, 128), (438, 0)} and all(status == '0' for status, _ in refined.values())
    for (m, suffix), (_, output) in refined.items():
        band(checker_dir, 'leaf-charge-suffix-band', HIGH2, m, 0, output, bool(suffix), suffix)
    assert Fraction(1, 2**114)+Fraction(6, 2**73-1)+Fraction(6, 2*HIGH3-1) < Fraction(1, 2**70)
    assert small_eligible(HIGH3, 256, 0) == [(22, 11)]
    high3 = cases('incomparable-max-bands.out')
    for (m, side), (status, output) in high3.items():
        assert (m, side) in {(22, 11), (256, 0)}
        if status == '0':
            band(checker_dir, 'leaf-charge-incomparable-band', HIGH3, m, side, output, bool(side), incomparable=True)
    assert not small_eligible(HIGH3, 604, 0, floor=256)
    census = HERE / 'incomparable-max-tail604-census.out'
    finished_shards = set()
    if census.exists():
        assert census.read_text().strip() == 'proved nodes=13057 splits=13618 max_bits=27'
        source = 'leaf-charge-incomparable-band'
        settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_PROJECTED_NONLEAF_DEADLINE_BITS=72,
                        E11_ANNULUS_LEAF=HIGH3, E11_PATH_MULTIPLIER=604)
        if checker_dir:
            replay_shard(checker_dir, source, 100000, 1000000, 999999, census.read_text().strip(), settings)
        checked = set()
        for partition, parity in (('even', 0), ('odd', 1)):
            ledger = HERE / f'incomparable-max-tail604-{partition}.out'
            if not ledger.exists():
                continue
            for line in ledger.read_text().splitlines():
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in range(parity, 8, 2) and shard not in checked
                checked.add(shard)
                if status == '0':
                    assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                    if checker_dir:
                        replay_shard(checker_dir, source, 1100000, 8, shard, output, settings)
                    finished_shards.add(shard)
                else:
                    assert status == '2' and output.startswith('incomplete: node limit')
        for parent, suffix in ((1, ''), (4, '-4')):
            subdivision = HERE / f'incomparable-max-tail604-subdivision{suffix}.out'
            if not subdivision.exists():
                continue
            assert parent in checked and parent not in finished_shards
            recognized = set()
            passed = set()
            for line in subdivision.read_text().splitlines():
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in (parent, parent+8) and shard not in recognized
                recognized.add(shard)
                if status == '0':
                    assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                    if checker_dir:
                        replay_shard(checker_dir, source, 1100000, 16, shard, output, settings)
                    passed.add(shard)
                else:
                    assert status == '2' and output.startswith('incomplete: node limit')
            if parent == 4 and 4 in recognized and 4 not in passed:
                deeper = HERE / 'incomparable-max-tail604-subdivision-4-deeper.out'
                if deeper.exists():
                    done = set()
                    checked_deeper = set()
                    for line in deeper.read_text().splitlines():
                        shard, status, output = line.split(maxsplit=2)
                        shard = int(shard)
                        assert shard in (4, 20) and shard not in checked_deeper
                        checked_deeper.add(shard)
                        if status == '0':
                            assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                            if checker_dir:
                                replay_shard(checker_dir, source, 1000000, 32, shard, output, settings)
                            done.add(shard)
                        else:
                            assert status == '2' and output.startswith('incomplete: node limit')
                    if done == {4, 20}:
                        passed.add(4)
            if passed == {parent, parent+8}:
                finished_shards.add(parent)
    closed_high3 = high3.get((22, 11), ('2',))[0] == '0' and (
        high3.get((256, 0), ('2',))[0] == '0' or finished_shards == set(range(8)))
    assert small_eligible(HIGH1, 256, 0) == [(184, 23)]
    assert not small_eligible(HIGH1, 316, 0, floor=256)
    incomparable_high1_exact = (HERE / 'incomparable-high1-exact184.out').read_text().strip()
    assert PROVED.fullmatch(incomparable_high1_exact)
    replay(checker_dir, 'leaf-charge-incomparable-band', 114, 650000, incomparable_high1_exact,
           E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1,
           E11_PATH_MULTIPLIER=184, E11_ANNULUS_EXACT_FIRST_PARENT=1, E11_RESERVED_SIDE=23)
    high1_tail = (HERE / 'incomparable-high1-tail316.out').read_text().strip()
    closed_high1 = bool(PROVED.fullmatch(high1_tail))
    if closed_high1:
        replay(checker_dir, 'leaf-charge-incomparable-band', 114, 1250000, high1_tail,
               E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1, E11_PATH_MULTIPLIER=316)
    high1_census = HERE / 'incomparable-high1-tail316-census.out'
    if not closed_high1 and high1_census.exists():
        expected = 'proved nodes=13057 splits=13618 max_bits=27'
        assert high1_census.read_text().strip() == expected
        settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4,
                        E11_ANNULUS_LEAF=HIGH1, E11_PATH_MULTIPLIER=316)
        if checker_dir:
            replay_shard(checker_dir, 'leaf-charge-incomparable-band', 100000, 1000000, 999999, expected, settings)
        checked = set()
        proved = set()
        for partition, parity in (('even', 0), ('odd', 1)):
            ledger = HERE / f'incomparable-high1-tail316-{partition}.out'
            if not ledger.exists():
                continue
            for line in ledger.read_text().splitlines():
                if line.startswith('witness '):
                    continue
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in range(parity, 4, 2) and shard not in checked
                checked.add(shard)
                if status == '0':
                    assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                    if checker_dir:
                        replay_shard(checker_dir, 'leaf-charge-incomparable-band', 1550000, 4, shard, output, settings)
                    proved.add(shard)
                else:
                    assert ((status == '2' and output.startswith('incomplete: node limit'))
                            or (status == '1' and output.startswith('near gap rho=')))
        closed_high1 = proved == set(range(4))
    assert incomparable_multipliers(HIGH1, 8192, 256) == [
        (454, [227]), (592, [37]), (2056, [257]), (2092, [523]), (2206, [1103]),
        (3046, [1523]), (3322, [11, 151]), (5872, [367]),
    ]
    refined_high1 = cases('incomparable-high1-refined-bands.out')
    assert set(refined_high1) == {(454, 227), (592, 37)}
    for (m, side), (status, output) in refined_high1.items():
        assert status == '0'
        replay(checker_dir, 'leaf-charge-incomparable-band', 114, 950000, output,
               E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1,
               E11_PATH_MULTIPLIER=m, E11_ANNULUS_EXACT_FIRST_PARENT=1, E11_RESERVED_SIDE=side)
    double_path = HERE / 'incomparable-high1-hereditary-bands.out'
    double_expected = {(2056, 257, 0), (2092, 523, 0), (2206, 1103, 0), (3046, 1523, 0), (3322, 11, 151)}
    checked_double = set()
    for line in double_path.read_text().splitlines():
        if line.startswith('witness '):
            continue
        mult, side, second, status, output = line.split(maxsplit=4)
        key = tuple(map(int, (mult, side, second)))
        if key == (4096, 0, 0):
            continue
        assert key in double_expected and key not in checked_double and status == '0' and PROVED.fullmatch(output)
        checked_double.add(key)
        replay(checker_dir, 'leaf-charge-double-band', 114, 750000, output,
               E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1,
               E11_PATH_MULTIPLIER=mult, E11_ANNULUS_EXACT_FIRST_PARENT=1,
               E11_RESERVED_SIDE=side, E11_SECOND_RESERVED_SIDE=second)
    assert checked_double == double_expected
    band_5872 = (HERE / 'incomparable-high1-exact5872.out').read_text().strip()
    tail_8192 = (HERE / 'incomparable-high1-tail8192.out').read_text().strip()
    if PROVED.fullmatch(band_5872):
        replay(checker_dir, 'leaf-charge-incomparable-band', 114, 950000, band_5872,
               E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1,
               E11_PATH_MULTIPLIER=5872, E11_ANNULUS_EXACT_FIRST_PARENT=1, E11_RESERVED_SIDE=367)
    if PROVED.fullmatch(tail_8192):
        replay(checker_dir, 'leaf-charge-incomparable-band', 114, 1550000, tail_8192,
               E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH1, E11_PATH_MULTIPLIER=8192)
    tail_replayed = bool(PROVED.fullmatch(tail_8192))
    narrow_census = HERE / 'incomparable-high1-tail8192-census.out'
    if not tail_replayed and narrow_census.exists():
        expected = 'proved nodes=13057 splits=13618 max_bits=27'
        assert narrow_census.read_text().strip() == expected
        settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4,
                        E11_ANNULUS_LEAF=HIGH1, E11_PATH_MULTIPLIER=8192)
        if checker_dir:
            replay_shard(checker_dir, 'leaf-charge-incomparable-band', 100000, 1000000, 999999, expected, settings)
        checked = set()
        proved = set()
        for partition, parity in (('even', 0), ('odd', 1)):
            ledger = HERE / f'incomparable-high1-tail8192-{partition}.out'
            if not ledger.exists():
                continue
            for line in ledger.read_text().splitlines():
                if line.startswith('witness '):
                    continue
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in range(parity, 8, 2) and shard not in checked
                checked.add(shard)
                if status == '0':
                    assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                    if checker_dir:
                        replay_shard(checker_dir, 'leaf-charge-incomparable-band', 1200000, 8, shard, output, settings)
                    proved.add(shard)
                else:
                    assert ((status == '2' and output.startswith('incomplete: node limit'))
                            or (status == '1' and output.startswith('near gap rho=')))
        split_one = HERE / 'incomparable-high1-tail8192-subdivision.out'
        if split_one.exists():
            assert 1 in checked and 1 not in proved
            finished = set()
            for line in split_one.read_text().splitlines():
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in (1, 9) and status == '0' and shard not in finished
                assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                if checker_dir:
                    replay_shard(checker_dir, 'leaf-charge-incomparable-band', 1100000, 16, shard, output, settings)
                finished.add(shard)
            if finished == {1, 9}:
                proved.add(1)
        split_four = HERE / 'incomparable-high1-tail8192-subdivision-4.out'
        split_twelve = HERE / 'incomparable-high1-tail8192-subdivision-12.out'
        if split_four.exists() and split_twelve.exists():
            assert 4 in checked and 4 not in proved
            finished = set()
            for line in split_four.read_text().splitlines():
                shard, status, output = line.split(maxsplit=2)
                shard = int(shard)
                assert shard in (4, 20) and shard not in finished
                if status == '0':
                    assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
                    if checker_dir:
                        replay_shard(checker_dir, 'leaf-charge-incomparable-band', 1000000, 32, shard, output, settings)
                    finished.add(shard)
                else:
                    assert status == '2' and output.startswith('incomplete: node limit')
            twelve = split_twelve.read_text().strip()
            if finished == {4, 20} and re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', twelve):
                if checker_dir:
                    replay_shard(checker_dir, 'leaf-charge-incomparable-band', 1100000, 16, 12, twelve, settings)
                proved.add(4)
        tail_replayed = proved == set(range(8))
    closed_high1 |= bool(PROVED.fullmatch(band_5872) and tail_replayed)
    closed_high2 = check_incomparable_high2(checker_dir)
    return sorted(menu-{HIGH1, HIGH2, HIGH3}), closed_high3, closed_high1, closed_high2


def checked_shards(path, rows, checker_dir, source, cap, count, settings):
    proof = set()
    seen = set()
    if not path.exists():
        return proof
    for line in path.read_text().splitlines():
        if line.startswith('witness '):
            continue
        shard, status, output = line.split(maxsplit=2)
        shard = int(shard)
        assert shard in rows and shard not in seen
        seen.add(shard)
        if status == '0':
            assert re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output)
            if checker_dir:
                replay_shard(checker_dir, source, cap, count, shard, output, settings)
            proof.add(shard)
        else:
            assert ((status == '2' and output.startswith('incomplete: node limit'))
                    or (status == '1' and output.startswith('near gap rho=')))
    return proof


def check_incomparable_high2(checker_dir):
    exact = [(244, [61]), (1468, [367]), (2356, [19, 31]), (3544, [443]), (7288, [911])]
    assert incomparable_multipliers(HIGH2, 8192, 2) == exact
    options = {(m, r[0], r[1] if len(r) == 2 else 0) for m, r in exact}
    checked = set()
    settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_PROJECTED_CHARGE=4, E11_ANNULUS_LEAF=HIGH2)
    for line in (HERE / 'incomparable-high2-hereditary-bands.out').read_text().splitlines():
        if line.startswith('witness '):
            continue
        mult, side, second, status, output = line.split(maxsplit=4)
        key = tuple(map(int, (mult, side, second)))
        if key == (8192, 0, 0):
            continue
        assert key in options and key not in checked and status == '0' and PROVED.fullmatch(output)
        checked.add(key)
        replay(checker_dir, 'leaf-charge-double-band', 114, 750000, output, **settings,
               E11_PATH_MULTIPLIER=mult, E11_ANNULUS_EXACT_FIRST_PARENT=1,
               E11_RESERVED_SIDE=side, E11_SECOND_RESERVED_SIDE=second)
    assert checked == options
    prefix = 'incomparable-high2-tail8192-'
    census = (HERE / (prefix+'census.out')).read_text().strip()
    assert census == 'proved nodes=13057 splits=13618 max_bits=27'
    settings['E11_PATH_MULTIPLIER'] = 8192
    if checker_dir:
        replay_shard(checker_dir, 'leaf-charge-double-band', 100000, 1000000, 999999, census, settings)
    proved = set()
    for parity, name in ((0, 'even'), (1, 'odd')):
        proved |= checked_shards(HERE / (prefix+name+'.out'), set(range(parity, 8, 2)),
                                 checker_dir, 'leaf-charge-double-band', 1250000, 8, settings)
    assert hashlib.sha256((HERE / 'leaf-charge-interval-band.cpp').read_bytes()).hexdigest() == SOURCE['leaf-charge-interval-band']
    settings['E11_COMPATIBLE_TAIL_PARENT'] = 1
    proved |= checked_shards(HERE / (prefix+'interval-witness-shards.out'), {3, 5}, checker_dir,
                             'leaf-charge-interval-band', 1300000, 8, settings)
    if checked_shards(HERE / (prefix+'interval-subdivision-1.out'), {1, 9}, checker_dir,
                      'leaf-charge-interval-band', 1100000, 16, settings) == {1, 9}:
        proved.add(1)
    deeper = checked_shards(HERE / (prefix+'interval-subdivision-4.out'), {4, 20}, checker_dir,
                            'leaf-charge-interval-band', 1000000, 32, settings)
    p12 = HERE / (prefix+'interval-subdivision-12.out')
    if p12.exists() and deeper == {4, 20}:
        output = p12.read_text().strip()
        if re.fullmatch(r'proved nodes=\d+ splits=13618 max_bits=\d+', output):
            if checker_dir:
                replay_shard(checker_dir, 'leaf-charge-interval-band', 1100000, 16, 12, output, settings)
            proved.add(4)
    return proved == set(range(8))


def replay_shard(checker_dir, source, cap, count, shard, expected, settings):
    env = {name: value for name, value in os.environ.items() if not name.startswith('E11_')}
    env.update({name: str(value) for name, value in settings.items()})
    cmd = [str((checker_dir / source).resolve()), 'e11-fermat', *map(str, (114, cap, 14, count, shard, *PREFIX))]
    result = subprocess.run(cmd, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == expected


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker-dir', type=Path)
    args = parser.parse_args()
    comparable_remaining, last_incomparable, high_incomparable, second_high_incomparable = check(args.checker_dir)
    print('comparable charged leaves remaining:', *comparable_remaining)
    print('largest incomparable charged leaf:', 'excluded' if last_incomparable else 'open')
    print('incomparable charged leaf', HIGH1, 'excluded' if high_incomparable else 'tail open')
    print('incomparable charged leaf', HIGH2, 'excluded' if second_high_incomparable else 'tail open')
