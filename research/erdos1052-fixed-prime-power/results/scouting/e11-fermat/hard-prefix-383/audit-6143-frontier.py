"""Audit frontier coverage and replay deferred ordinals in p7=6143 cases."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).parent
CASES = {
    '131071-ones': dict(p8=131071, charge=0, kind=1, census='6143-131071-q0-ones-depth14-census.out',
                        stage='6143-131071-ones-ordinal', cap=2_800_000, ordinal_cap=60_000,
                        source='eight-ordinal.cpp', sha='db09b2748396854c72397fb8ddb4209481b0e719ee0f9f52ad5622d4188662fd'),
    '8191-q1': dict(p8=8191, charge=1, kind=None, census='6143-8191-q1-sparse-census.out',
                    stage='6143-8191-q1-sparse-ordinal', cap=3_000_000, ordinal_cap=85_000,
                    source='eight-sparse-ordinal.cpp', sha='aa1ff413df9f976826b936b5235bfd0642bffa2589670de13f89149e540a2548'),
    '8191-ones': dict(p8=8191, charge=0, kind=1, census='6143-8191-q0-ones-sparse-census.out',
                      stage='6143-8191-q0-ones-sparse-ordinal', cap=3_000_000, ordinal_cap=85_000,
                      source='eight-sparse-ordinal.cpp', sha='aa1ff413df9f976826b936b5235bfd0642bffa2589670de13f89149e540a2548'),
}
  
def stdout(name):
    return (HERE / name).read_text().strip()


def run(checker, case, cap, count, shard, ordinal_cap=0, skip=None, residue=False, shape=0):
    env = dict(os.environ, E11_OPTIONAL_LEAF_CHARGE=str(case['charge']))
    if case['kind']:
        env['E11_NONLEAF_POSITIVE_KIND'] = str(case['kind'])
    if ordinal_cap:
        env['E11_ORDINAL_NODES'] = str(ordinal_cap)
        env['E11_LOG_ORDINALS'] = '1'
    if skip:
        env['E11_SKIP_PROVED_ORDINALS'] = str(skip.resolve())
    if residue:
        env['E11_CHARGE_SCREEN_PARENTS'] = '1'
    if shape:
        env['E11_CHARGE_SHAPE'] = str(shape)
    command = [str(checker.resolve()), 'e11-fermat', '114', *map(str, (cap, 14, count, shard, 23, 31, 127, 383, 6143, case['p8']))]
    return subprocess.run(command, env=env, text=True, capture_output=True, check=False)


def phases(case, name):
    yield case['stage'], case['cap'], case['ordinal_cap'], None
    if name == '8191-ones':
        for number, cap in ((1, 3_000_000), (2, 3_300_000), (3, 3_300_000)):
            stem = case['stage']+f'-resume{number}'
            if (HERE / (stem+'.out')).exists():
                yield stem, cap, 60_000, HERE / (stem+'.skip')


def check(name, checker=None, residue_checker=None, shape_checker=None, marked_checker=None):
    case = CASES[name]
    assert hashlib.sha256((HERE / case['source']).read_bytes()).hexdigest() == case['sha']
    census = stdout(case['census'])
    census_result = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', census)
    ancestors, count = map(int, census_result.groups())
    if checker:
        assert run(checker, case, 100000, 1000000, 999999).stdout.strip() == census
    records = {}
    complete_census = False
    total_nodes = 0
    for stem, cap, ordinal_cap, skip in phases(case, name):
        stage = stdout(stem+'.out')
        if not stage:
            continue
        skipped = set(map(int, skip.read_text().split())) if skip else set()
        assert skipped == set(records), (stem, 'skip list differs from prior dispositions')
        finished = re.fullmatch(r'(?:conditional )?proved nodes=(\d+) splits=(\d+) max_bits=\d+(?: deferred=(\d+))?', stage)
        incomplete = re.fullmatch(r'incomplete: node limit nodes=(\d+) splits=(\d+) max_bits=\d+', stage)
        assert finished or incomplete, stage
        result = finished or incomplete
        stage_nodes, stage_count = map(int, result.groups()[:2])
        total_nodes += stage_nodes
        stage_records = {}
        for line in stdout(stem+'.log').splitlines():
            if line.startswith('nodes='):
                continue
            match = re.fullmatch(r'ordinal=(\d+) (proved|deferred) nodes=(\d+)', line)
            ordinal_text, state, nodes = match.groups()
            ordinal = int(ordinal_text)
            assert ordinal not in stage_records and ordinal not in skipped and ordinal < stage_count
            stage_records[ordinal] = (state, int(nodes))
        if finished:
            assert stage_count == count
            assert set(stage_records) == set(range(count))-skipped
            assert sum(nodes for _, nodes in stage_records.values()) + ancestors == stage_nodes
            assert sum(state == 'deferred' for state, _ in stage_records.values()) == int(finished.group(3) or 0)
            complete_census = True
        else:
            assert stage_nodes == cap + 1 and stage_count <= count
        records.update(stage_records)
        if checker:
            first = run(checker, case, cap, 1, 0, ordinal_cap, skip)
            assert first.stdout.strip() == stage and first.stderr.strip() == stdout(stem+'.log')
    closed = {ordinal for ordinal, (state, _) in records.items() if state == 'proved'}
    deferred = {ordinal for ordinal, (state, _) in records.items() if state == 'deferred'}
    paths = sorted(HERE.glob('6143-131071-ones-deferred*-650k.out')) if name == '131071-ones' else sorted(HERE.glob(case['stage']+'-retry-*.out'))
    for path in paths:
        for line in path.read_text().splitlines():
            ordinal, status, output = line.split(maxsplit=2)
            ordinal = int(ordinal)
            assert ordinal in deferred and ordinal not in closed
            if status != '0':
                assert status == '2' and output.startswith('incomplete: node limit')
                continue
            match = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', output)
            nodes, splits = map(int, match.groups())
            assert splits == count
            if checker:
                cap = 650_000 if name == '131071-ones' else int(path.stem.split('-')[-1])
                assert run(checker, case, cap, 1000000, ordinal).stdout.strip() == output
            closed.add(ordinal)
            total_nodes += nodes
    if name == '8191-q1':
        assert hashlib.sha256((HERE / 'eight-residue.cpp').read_bytes()).hexdigest() == '430bb53d2f903e2821dc3e49713767853e14aaa20b46a92f843656887c4b6c00'
        output = stdout('6143-8191-q1-22-residue.out')
        match = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', output)
        if match:
            nodes, splits = map(int, match.groups())
            assert 22 in deferred and 22 not in closed and splits == count
            if residue_checker:
                assert run(residue_checker, case, 1700000, 1000000, 22, residue=True).stdout.strip() == output
            closed.add(22)
            total_nodes += nodes
    if name == '8191-ones':
        assert hashlib.sha256((HERE / 'eight-residue.cpp').read_bytes()).hexdigest() == '430bb53d2f903e2821dc3e49713767853e14aaa20b46a92f843656887c4b6c00'
        first_skip = HERE / '6143-8191-q0-ones-sparse-ordinal-residue-first57.skip'
        last_skip = HERE / '6143-8191-q0-ones-sparse-ordinal-residue-last6.skip'
        first_targets = set(range(count)) - set(map(int, first_skip.read_text().split()))
        last_targets = set(range(count)) - set(map(int, last_skip.read_text().split()))
        assert len(first_targets) == 57 and len(last_targets) == 6 and not first_targets & last_targets
        assert first_targets | last_targets == deferred
        batches = [(f'6143-8191-q0-ones-residue57-{shard}', first_skip, first_targets, 3, shard) for shard in range(3)]
        batches.append(('6143-8191-q0-ones-residue6', last_skip, last_targets, 1, 0))
        for stem, skip, targets, modulus, shard in batches:
            if not (HERE / (stem+'.out')).exists():
                continue
            terminal = stdout(stem+'.out')
            if not terminal:
                continue
            finished = re.fullmatch(r'conditional proved nodes=(\d+) splits=(\d+) max_bits=\d+(?: deferred=(\d+))?', terminal)
            incomplete = re.fullmatch(r'incomplete: node limit nodes=(\d+) splits=(\d+) max_bits=\d+', terminal)
            assert finished or incomplete
            batch_nodes, batch_count = map(int, (finished or incomplete).groups()[:2])
            total_nodes += batch_nodes
            selected = {ordinal for ordinal in targets if ordinal % modulus == shard}
            batch = {}
            for line in stdout(stem+'.log').splitlines():
                if line.startswith('nodes='):
                    continue
                match = re.fullmatch(r'ordinal=(\d+) (proved|deferred) nodes=(\d+)', line)
                ordinal, state, nodes = match.groups()
                ordinal = int(ordinal)
                assert ordinal in selected and ordinal not in batch
                batch[ordinal] = (state, int(nodes))
            if finished:
                assert batch_count == count and set(batch) == selected
                assert sum(nodes for _, nodes in batch.values()) + ancestors == batch_nodes
                assert sum(state == 'deferred' for state, _ in batch.values()) == int(finished.group(3) or 0)
            else:
                assert batch_nodes == 3_600_001
            if residue_checker:
                run_batch = run(residue_checker, case, 3600000, modulus, shard, 500000, skip=skip, residue=True)
                assert run_batch.stdout.strip() == terminal and run_batch.stderr.strip() == stdout(stem+'.log')
            closed.update(ordinal for ordinal, (state, _) in batch.items() if state == 'proved')
        assert hashlib.sha256((HERE / 'eight-charge-shape.cpp').read_bytes()).hexdigest() == '9ff5cf06258f43dbc3485e9f63d179f1fca9b19d59928636a832d9059bb2e81f'
        assert hashlib.sha256((HERE / 'eight-charge-shape-strong.cpp').read_bytes()).hexdigest() == '7769c2ef3112f543f42a2302030db16b1ed9dd985cda93d005ca3468da675f23'
        first_shape = re.search(r'^1 0 proved nodes=(\d+) splits=(\d+) max_bits=\d+$', stdout('6143-8191-q0-69-charge-shape.out'), re.M)
        second_shape = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', stdout('6143-8191-q0-69-charge-shape-strong.out'))
        if first_shape and second_shape:
            assert 69 in deferred and int(first_shape.group(2)) == int(second_shape.group(2)) == count
            closed.add(69)
            total_nodes += int(first_shape.group(1)) + int(second_shape.group(1))
        untried_skip = HERE / '6143-8191-q0-ones-remaining-untried.skip'
        heavy_skip = HERE / '6143-8191-q0-ones-remaining-heavy.skip'
        untried = set(range(count)) - set(map(int, untried_skip.read_text().split()))
        heavy = set(range(count)) - set(map(int, heavy_skip.read_text().split()))
        assert len(untried) == 9 and len(heavy) == 6 and not untried & heavy
        assert untried | heavy == set(range(count))-closed
        direct = [(f'6143-8191-q0-ones-untried-{k}', untried_skip, untried, 2, k, 3_800_000, 700_000, 0) for k in range(2)]
        combinations = [(f'6143-8191-q0-ones-heavy-shape{k}', heavy_skip, heavy, 1, 0, 3_900_000, 1_050_000, k) for k in (1, 2)]
        shapes_closed = {1: set(), 2: set()}
        for stem, skip, targets, modulus, shard, cap, ordinal_cap, shape in direct + combinations:
            if not (HERE / (stem+'.out')).exists():
                continue
            terminal = stdout(stem+'.out')
            if not terminal:
                continue
            finished = re.fullmatch(r'conditional proved nodes=(\d+) splits=(\d+) max_bits=\d+(?: deferred=(\d+))?', terminal)
            incomplete = re.fullmatch(r'incomplete: node limit nodes=(\d+) splits=(\d+) max_bits=\d+', terminal)
            assert finished or incomplete
            batch_nodes, batch_count = map(int, (finished or incomplete).groups()[:2])
            total_nodes += batch_nodes
            selected = {ordinal for ordinal in targets if ordinal % modulus == shard}
            batch = {}
            for line in stdout(stem+'.log').splitlines():
                if line.startswith('nodes='):
                    continue
                match = re.fullmatch(r'ordinal=(\d+) (proved|deferred) nodes=(\d+)', line)
                ordinal, state, nodes = match.groups()
                ordinal = int(ordinal)
                assert ordinal in selected and ordinal not in batch
                batch[ordinal] = (state, int(nodes))
            if finished:
                assert batch_count == count and set(batch) == selected
                assert sum(nodes for _, nodes in batch.values()) + ancestors == batch_nodes
                assert sum(state == 'deferred' for state, _ in batch.values()) == int(finished.group(3) or 0)
            else:
                assert batch_nodes == cap + 1
            verifier = shape_checker if shape else checker
            if verifier:
                run_batch = run(verifier, case, cap, modulus, shard, ordinal_cap, skip=skip, residue=bool(shape), shape=shape)
                assert run_batch.stdout.strip() == terminal and run_batch.stderr.strip() == stdout(stem+'.log')
            covered = {ordinal for ordinal, (state, _) in batch.items() if state == 'proved'}
            if shape:
                shapes_closed[shape].update(covered)
            else:
                closed.update(covered)
        local_check = __import__('runpy').run_path(str(HERE / 'audit-6143-local.py'))['check']
        for ordinal in (20, 38, 1059):
            if not (HERE / f'6143-8191-q0-{ordinal}-shape2-local.out').exists():
                continue
            finished, _, nodes = local_check(ordinal, shape_checker if ordinal == 20 else marked_checker)
            if finished:
                assert ordinal in heavy
                shapes_closed[2].add(ordinal)
                total_nodes += nodes
        direct_marked = HERE / '6143-8191-q0-ones-marked-shape2-1550000.out'
        if direct_marked.exists():
            assert hashlib.sha256((HERE / 'eight-marked.cpp').read_bytes()).hexdigest() == 'c51ed2a9306636c6c1743921c48d0ddc1fc11090e4b4f2ebead85e843a5848a7'
            for line in direct_marked.read_text().splitlines():
                ordinal, status, output = line.split(maxsplit=2)
                ordinal = int(ordinal)
                assert ordinal in (1064, 3388)
                if status != '0':
                    assert status == '2' and output.startswith('incomplete: node limit')
                    continue
                match = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', output)
                nodes, splits = map(int, match.groups())
                assert splits == count
                if marked_checker:
                    replay = run(marked_checker, case, 1550000, 1000000, ordinal, residue=True, shape=2)
                    assert replay.stdout.strip() == output
                shapes_closed[2].add(ordinal)
                total_nodes += nodes
        closed.update(shapes_closed[1] & shapes_closed[2])
        direct_3092 = re.fullmatch(r'proved nodes=(\d+) splits=(\d+) max_bits=\d+', stdout('6143-8191-q0-3092-residue.out'))
        if direct_3092:
            nodes, splits = map(int, direct_3092.groups())
            assert 3092 in untried and splits == count
            if residue_checker:
                replay = run(residue_checker, case, 1500000, 1000000, 3092, residue=True)
                assert replay.stdout.strip() == stdout('6143-8191-q0-3092-residue.out')
            closed.add(3092)
            total_nodes += nodes
    remaining = sorted(set(range(count))-closed)
    return complete_census and not remaining, remaining, total_nodes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', choices=CASES)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--residue-checker', type=Path)
    parser.add_argument('--shape-checker', type=Path)
    parser.add_argument('--marked-checker', type=Path)
    args = parser.parse_args()
    complete, remain, nodes = check(args.case, args.checker, args.residue_checker, args.shape_checker, args.marked_checker)
    print(args.case, 'closed' if complete else 'open', 'remaining', len(remain), 'nodes', nodes)
    if len(remain) <= 100:
        print(*remain)
