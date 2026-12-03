"""Check the two cost-one optional leaves after 23, 31, 47, 127, 383."""

import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, count
import os
from pathlib import Path
from runpy import run_path
import subprocess
import sys


ROOT = Path(__file__).parent
PREFIX = (23, 31, 47, 127, 383)
SOURCE_HASH = '9bdc5ff616689cbaffbdd4bbe0fa4038cb5053063c5be128c415c307cd001005'
BAND_HASH = 'fd38bed9cb93a22fe6ad36f1ea8e0c17dc0851d9d027ceb42f0a47af9ba7bb9c'
INTERVAL_HASH = '2751952f260cedca7f9eb432e6f02e02b733a0233ed79ebbab82a83f8874a71e'
FULL_PROJECTION_HASH = 'e1e32f91796d7ef7dc9d26e8470536ac617fa658cc920352da829911361e6dcb'
RANK_HASH = '430bb53d2f903e2821dc3e49713767853e14aaa20b46a92f843656887c4b6c00'
KNOWN_LEAVES = {5, 11, 23, 31, 47, 127, 383, 6143}
FORBIDDEN = {3, 7, 17, 67, 83, 331, 661}
sys.path.insert(0, str(ROOT.parents[1] / 'cyclotomic'))
from check_e11_fork_threshold import allowed_label, neutral_starts
from check_two_pure_ray_gains import is_prime

row_result = run_path(str(ROOT / 'leaf-prefix-optional-charge-audit.py'))['row_result']


def checked_pairs(checker=None):
    source = ROOT / 'hard-prefix-383/eight-forced-leaves.cpp'
    assert sha256(source.read_bytes()).hexdigest() == SOURCE_HASH
    labels = [p for b in range(1, 92) if (p := 3 * 2**b - 1) > PREFIX[-1]
              and p < 2**92 and allowed_label(p)]
    possible = set(combinations(labels, 2))
    assert len(possible) == 28 and labels[0] == 6143
    assert all(p > 6143 for p in neutral_starts(PREFIX[-1]))
    closed = set()
    for file, cap, prescribed_6143 in (
        ('leaf-prefix-383-forced-pairs.out', 650_000, False),
        ('leaf-prefix-383-forced-p6143.out', 2_300_000, True),
    ):
        seen = set()
        for line in (ROOT / file).read_text().splitlines():
            if prescribed_6143:
                second, status, output = line.split(maxsplit=2)
                pair = 6143, int(second)
            else:
                first, second, status, output = line.split(maxsplit=3)
                pair = int(first), int(second)
            assert pair in possible and pair not in seen
            seen.add(pair)
            if row_result(status, output, cap, 0) is None:
                continue
            closed.add(pair)
            if checker:
                replay(checker, pair, prescribed_6143, cap, output)
    return possible, closed


def replay(checker, pair, prescribed_6143, cap, output):
    env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
    env.update(E11_OPTIONAL_LEAF_CHARGE='1' if prescribed_6143 else '2',
               E11_OPTIONAL_POSITIVE_KIND='1', E11_CHARGE_SCREEN_PARENTS='1')
    if prescribed_6143:
        env['E11_CHARGED_LEAF_FIRST'] = str(pair[1])
        leaves = (*PREFIX, 6143)
    else:
        env['E11_CHARGED_LEAF_FIRST'] = str(pair[0])
        env['E11_CHARGED_LEAF_SECOND'] = str(pair[1])
        leaves = PREFIX
    command = [str(checker.resolve()), 'e11-fermat', *map(str, (114, cap, 0, 1, 0, *leaves))]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == output


def parent_options(leaf):
    options = set()
    for multiplier in range(4, 256, 2):
        side = multiplier // (multiplier & -multiplier)
        if side != 1 and (side <= 5 or side in {7, 17, 67, 83} or not is_prime(side)):
            continue
        if multiplier % 3 == 1 and allowed_label(multiplier * leaf - 1):
            options.add((leaf, multiplier, 0 if side == 1 else side, 'exact'))
    tail = next(m for m in count(256, 2) if m % 3 == 1 and allowed_label(m * leaf - 1))
    return options | {(leaf, tail, 0, 'tail')}


def odd_factors(value):
    value //= value & -value
    result = []
    factor = 3
    while factor * factor <= value:
        while value % factor == 0:
            result.append(factor)
            value //= factor
        factor += 2
    if value > 1:
        result.append(value)
    return tuple(result)


@lru_cache(maxsize=None)
def possible_sides(multiplier):
    if multiplier % 3 != 1:
        return None
    tops = odd_factors(multiplier)
    owners = {5: 19}
    checked = set()

    def reserve(child, parent):
        if child in owners and owners[child] != parent:
            return False
        owners[child] = parent
        if child in FORBIDDEN:
            return False
        if child in checked:
            return True
        checked.add(child)
        factors = odd_factors(child + 1)
        ordinary = tuple(p for p in factors if p != 3)
        if not ordinary:
            return child in KNOWN_LEAVES or (child > 6143 and not factors)
        if 3 in factors or len(set(ordinary)) != len(ordinary):
            return False
        return all(reserve(p, child) for p in ordinary)

    if len(set(tops)) != len(tops) or not all(reserve(p, 0) for p in tops):
        return None
    return tops


def refined_parent_options(leaf, limit):
    options = set()
    for multiplier in range(4, limit, 2):
        sides = possible_sides(multiplier)
        if sides is not None and allowed_label(multiplier * leaf - 1):
            options.add((leaf, multiplier, sides[0] if sides else 0, 'exact'))
    tail = next(m for m in count(limit, 2) if m % 3 == 1 and allowed_label(m * leaf - 1))
    return options | {(leaf, tail, 0, 'tail')}


def checked_bands(possible, checker=None, interval_checker=None):
    source = ROOT / 'hard-prefix-383/leaf-charge-required-band.cpp'
    assert sha256(source.read_bytes()).hexdigest() == BAND_HASH
    interval_source = ROOT / 'hard-prefix-383/leaf-charge-interval-q2.cpp'
    assert sha256(interval_source.read_bytes()).hexdigest() == INTERVAL_HASH
    cases_by_pair = {pair: parent_options(pair[1]) for pair in possible if pair[0] == 6143}
    cases = set().union(*cases_by_pair.values())
    refined = {pair: refined_parent_options(pair[1], 4096) for pair in cases_by_pair}
    refined_cases = set().union(*refined.values())
    high_limits = {
        108086391056891903: (16384, 32768),
        55340232221128654847: (100000,),
    }
    extended = {pair: [refined_parent_options(pair[1], limit) for limit in high_limits.get(pair[1], ())]
                for pair in cases_by_pair}
    extended_cases = set().union(*(options for checks in extended.values() for options in checks))
    assert len(cases) == 19
    assert len(refined_cases) == 42
    closed = set()
    ledgers = (
        ('bands', 950_000, checker), ('band-retry', 4_200_000, checker),
        ('side-forests', 1_250_000, checker), ('high-bands', 1_400_000, checker),
        ('extended-bands', 4_200_000, checker), ('interval-tails', 4_200_000, interval_checker),
    )
    for stem, cap, solver in ledgers:
        file = f'leaf-prefix-383-forced-p6143-{stem}.out'
        for line in (ROOT / file).read_text().splitlines():
            leaf, mult, side, kind, status, output = line.split(maxsplit=5)
            key = int(leaf), int(mult), int(side), kind
            assert key in cases | refined_cases | extended_cases and key not in closed
            assert row_result(status, output, cap, 0)
            closed.add(key)
            if solver:
                replay_band(solver, key, cap, output, stem == 'interval-tails')
    complete = {pair for pair in cases_by_pair if any(
        options <= closed for options in (cases_by_pair[pair], refined[pair], *extended[pair]))}
    for pair, checks in extended.items():
        if checks:
            residual = sorted(checks[-1] - closed)
            print('Extended parent bands still open:', pair[1], residual)
    return cases, refined_cases, closed, complete


def replay_band(checker, case, cap, output, interval):
    leaf, multiplier, side, kind = case
    env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
    env.update(E11_OPTIONAL_LEAF_CHARGE='0', E11_PROJECTED_CHARGE='4',
               E11_ANNULUS_LEAF=str(leaf), E11_PATH_MULTIPLIER=str(multiplier))
    if kind == 'exact':
        env['E11_ANNULUS_EXACT_FIRST_PARENT'] = '1'
    if side:
        env['E11_RESERVED_SIDE'] = str(side)
    if interval:
        env['E11_REQUIRE_COMPATIBLE_TAIL'] = '1'
    command = [str(checker.resolve()), 'e11-fermat', *map(str, (117, cap, 0, 1, 0, *PREFIX, 6143))]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == output


def checked_neutral_pairs(possible, rank_checker):
    source = ROOT / 'hard-prefix-383/exact-seven-full-charge.cpp'
    assert sha256(source.read_bytes()).hexdigest() == FULL_PROJECTION_HASH
    projected = set()
    for line in (ROOT / 'leaf-prefix-383-q2-neutral-projection.out').read_text().splitlines():
        leaf, status, output = line.split(maxsplit=2)
        pair = 6143, int(leaf)
        assert pair in possible and pair not in projected
        assert row_result(status, output, 1_800_000, 0) is not None
        projected.add(pair)
    neutrals = {p for p in neutral_starts(6143) if p < 2**60}
    assert neutrals == {8191, 131071, 524287, 2147483647}
    pending = {pair: set(neutrals) for pair in projected}
    seen = set()
    for line in (ROOT / 'leaf-prefix-383-q2-neutral-continuations.out').read_text().splitlines():
        leaf, neutral, status, output = line.split(maxsplit=3)
        pair, neutral = (6143, int(leaf)), int(neutral)
        key = pair, neutral
        assert neutral in pending[pair] and key not in seen
        seen.add(key)
        if row_result(status, output, 2_400_000, 0) is not None:
            pending[pair].remove(neutral)
    second = checked_second_neutral(projected, rank_checker)
    for leaf, labels in sorted(second.items()):
        if not labels:
            pending[6143, leaf].discard(8191)
        else:
            print('Second neutral leaves still open for charged pair 6143', leaf, ':', *sorted(labels))
    for pair, labels in sorted(pending.items()):
        print('Neutral leaves still open for charged pair', *pair, ':', *sorted(labels))
    return {pair for pair, labels in pending.items() if not labels}


def neutral_menu(previous, bits):
    limit = (1 << (bits + 3)) - 1
    return {p for p in neutral_starts(previous) if p < limit}


def checked_second_neutral(projected, rank_checker):
    settings = {
        'fourth': ({(p, 131071, 524287): (86, 3_200_000)
                    for p in (786431, 51539607551, 824633720831)}, 2_900_000),
        'third': ({(51539607551, 131071): (58, 3_000_000),
                   (786431, 131071): (68, 1_800_000), (824633720831, 131071): (68, 1_800_000)}, 2_900_000),
        'second': ({(p,): (68 if p in {786431, 824633720831} else 58, 2_100_000)
                    for _, p in projected}, 2_300_000),
    }
    closed = set()
    for level, (expected, replay_cap) in settings.items():
        pending = check_neutral_depth(level, expected, replay_cap, closed)
        closed = {prefix for prefix, labels in pending.items() if not labels}
        if level == 'fourth':
            closed.update(checked_charged_rank(rank_checker))
        if level != 'second':
            for prefix, labels in sorted(pending.items()):
                print(f'{level.capitalize()} neutral leaves still open:', *prefix, ':', *sorted(labels))
    return {prefix[0]: labels for prefix, labels in pending.items()}


def checked_charged_rank(checker):
    source = ROOT / 'hard-prefix-383/eight-residue.cpp'
    assert sha256(source.read_bytes()).hexdigest() == RANK_HASH
    expected = {p: {n for n in neutral_menu(524287, 68) if n < p}
                for p in (786431, 824633720831)}
    assert expected == {786431: set(), 824633720831: {2147483647}}
    pending = {p: labels | {0} for p, labels in expected.items()}
    seen = set()
    for line in (ROOT / 'leaf-prefix-383-q2-anchored-charge-rank.out').read_text().splitlines():
        leaf, neutral, status, output = line.split(maxsplit=3)
        leaf, neutral = int(leaf), int(neutral)
        assert neutral in pending[leaf] and (leaf, neutral) not in seen
        seen.add((leaf, neutral))
        if row_result(status, output, 3_900_000, 0) is not None:
            pending[leaf].remove(neutral)
            if checker:
                replay_charged_rank(checker, leaf, neutral, output)
    return {(leaf, 131071, 524287) for leaf, labels in pending.items() if not labels}


def replay_charged_rank(checker, leaf, neutral, output):
    env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
    env.update(E11_OPTIONAL_LEAF_CHARGE='0', E11_CHARGE_SCREEN_PARENTS='1')
    leaves = (*PREFIX, 6143, 8191, 131071, 524287)
    if neutral:
        leaves = (*leaves, neutral)
    command = [str(checker.resolve()), 'e11-fermat',
               *map(str, (117, 3_900_000, 0, 1, 0, *leaves, leaf))]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == output


def check_neutral_depth(level, expected, replay_cap, closed_children):
    count = len(next(iter(expected)))
    stem = f'leaf-prefix-383-q2-{level}-neutral'
    pending = {}
    for line in (ROOT / f'{stem}-projection.out').read_text().splitlines():
        fields = line.split(maxsplit=count + 2)
        prefix = tuple(map(int, fields[:count]))
        bits, status, output = fields[count:]
        expected_bits, cap = expected[prefix]
        assert int(bits) == expected_bits and prefix not in pending
        assert row_result(status, output, cap, 0) is not None
        previous = prefix[-1] if count > 1 else 8191
        pending[prefix] = neutral_menu(previous, expected_bits)
    seen = set()
    for line in (ROOT / f'{stem}-continuations.out').read_text().splitlines():
        fields = line.split(maxsplit=count + 2)
        prefix = tuple(map(int, fields[:count]))
        label, status, output = fields[count:]
        label = int(label)
        assert label in pending[prefix] and (*prefix, label) not in seen
        seen.add((*prefix, label))
        if row_result(status, output, replay_cap, 0) is not None:
            pending[prefix].remove(label)
    for child in closed_children:
        pending[child[:-1]].discard(child[-1])
    return pending


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--band-checker', type=Path)
    parser.add_argument('--interval-checker', type=Path)
    parser.add_argument('--rank-checker', type=Path)
    args = parser.parse_args()
    possible, closed = checked_pairs(args.checker)
    cases, refined, closed_bands, pairs_by_bands = checked_bands(
        possible, args.band_checker, args.interval_checker)
    print(f'Excluded {len(closed_bands & cases)} of {len(cases)} coarse parent bands')
    print(f'Excluded {len(closed_bands & refined)} of {len(refined)} refined parent bands')
    closed.update(pairs_by_bands)
    closed.update(checked_neutral_pairs(possible, args.rank_checker))
    print(f'Excluded {len(closed)} of {len(possible)} pairs')
    for pair in sorted(possible - closed):
        print(*pair)
