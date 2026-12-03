"""Audit the currently recorded descendant partitions of the selected prefix."""

from pathlib import Path
import re
from runpy import run_path


ROOT = (23, 31, 127, 383)
HERE = Path(__file__).parent
menu = run_path(str(HERE / 'seventh-menu.py'))
next_leaf_menu, charge = menu['next_leaf_menu'], menu['charge']


def results(name, group=None):
    result = {}
    for line in (HERE / name).read_text().splitlines():
        parts = line.split(maxsplit=2 if group is None else 3)
        if group is not None:
            if int(parts.pop(0)) != group:
                continue
        label, status, output = parts
        assert int(label) not in result
        assert re.fullmatch(r'(proved|incomplete: node limit) nodes=\d+ splits=0 max_bits=\d+', output)
        assert status == ('0' if output.startswith('proved') else '2')
        result[int(label)] = status == '0'
    return result


def audit(prefix, bits, projection_log, ledger, overrides=None, children=None):
    assert re.fullmatch(r'proved nodes=\d+ splits=0 max_bits=\d+\n', (HERE / projection_log).read_text())
    cutoff, options = next_leaf_menu(prefix, bits)
    candidates = {p for p, _ in options}
    assert set(ledger) <= candidates
    passed = {p for p, ok in ledger.items() if ok}
    if overrides:
        assert set(overrides) <= candidates
        passed.update(p for p, ok in overrides.items() if ok)
    if children:
        assert set(children) <= candidates
        passed.update(p for p, complete in children.items() if complete)
    remain = sorted(candidates-passed)
    print(*prefix, 'cutoff', cutoff, 'excluded', len(passed), 'of', len(candidates), 'remaining', remain)
    return not remain


def eighth_charge_8191(ledger):
    closed = {p: set() for p, ok in ledger.items() if not ok}
    seen = set()
    remaining = 5 - sum(map(charge, (*ROOT, 8191)))
    for line in (HERE / 'leaf-8191-charge.out').read_text().splitlines():
        label, cost, status, output = line.split(maxsplit=3)
        p, j = int(label), int(cost)
        assert p in closed and (p, j) not in seen and 0 <= j <= remaining - charge(p)
        seen.add((p, j))
        match = re.fullmatch(r'(proved|incomplete: node limit) nodes=(\d+) splits=0 max_bits=\d+', output)
        assert match
        verdict, nodes = match.groups()
        if status == '0':
            assert verdict == 'proved' and 0 < int(nodes) <= 2_300_000
            closed[p].add(j)
        else:
            assert status == '2' and verdict == 'incomplete: node limit' and int(nodes) == 2_300_001
    partitions = {(524287, 0): 23517, (131071, 1): 6647, (131071, 0): 22164}
    for (p, j), census in partitions.items():
        seen_shards, passed_shards = set(), set()
        for line in (HERE / f'leaf-8191-shards-{p}-{j}.out').read_text().splitlines():
            match = re.fullmatch(r'(\d+) (0|2) (proved|incomplete: node limit) '
                                 r'nodes=(\d+) splits=(\d+) max_bits=\d+', line)
            assert match
            shard, status, verdict, nodes, splits = match.groups()
            shard, nodes, splits = int(shard), int(nodes), int(splits)
            assert 0 <= shard < 12 and shard not in seen_shards
            seen_shards.add(shard)
            if status == '0':
                assert verdict == 'proved' and 0 < nodes <= 8_000_000 and splits == census
                passed_shards.add(shard)
            else:
                assert verdict == 'incomplete: node limit' and nodes == 8_000_001 and splits <= census
        print('Eighth-label charge partition after 8191', p, j, len(passed_shards), 'of 12')
        if len(passed_shards) == 12:
            closed[p].add(j)
    unresolved = {p: j for p, passed in closed.items()
                  if (j := sorted(set(range(remaining - charge(p) + 1)) - passed))}
    print('Remaining eighth labels and optional charges after 8191', unresolved)
    return {p: p not in unresolved for p in closed}


if __name__ == '__main__':
    a = ROOT + (1151, 6143, 8191, 131071, 524287)
    twelfth = audit(a, 74, 'projection-p11-1151.out', results('twelve-1151-600k.out'))
    eleventh = audit(a[:-1], 70, 'projection-p10-1151.out', results('eleven-1151-450k.out'), children={a[-1]: twelfth})
    tenth = audit(a[:-2], 68, 'projection-p9-1151-6143-8191.out', results('ten-1151-6143-8191-450k.out'), children={a[-2]: eleventh})
    ninth = audit(a[:-3], 62, 'projection-p8-1151-6143.out', results('nine-1151-460k.out', 6143), children={a[-3]: tenth})
    audit_1151 = run_path(str(HERE / 'audit-1151-charge.py'))['check']
    closed_1151, _, _ = audit_1151()
    paired_1151 = {(p9, p10) for p9, p10, j in closed_1151
                   if j == 0 and (p9, p10, 1) in closed_1151}
    ninth_children = {
        p: audit(ROOT+(1151,8191,p), 68, f'projection-p9-1151-8191-{p}.out',
                 results('ten-1151-8191-330k.out', p),
                 overrides={p10: True for p9, p10 in paired_1151 if p9 == p})
        for p in (131071, 524287)
    }
    ninth_alternate = audit(ROOT+(1151,8191), 62, 'projection-p8-1151-8191.out', results('nine-1151-460k.out', 8191), children=ninth_children)
    eighth = audit(ROOT+(1151,), 55, 'projection-p7-1151.out', results('eight-1151-450k.out'), children={6143: ninth, 8191: ninth_alternate})
    certified_6143 = run_path(str(HERE / 'audit-6143.py'))['check']()
    eighth_alternate = audit(ROOT+(6143,), 55, 'projection-p7-6143.out',
                             results('eight-6143-330k.out'),
                             overrides=dict.fromkeys(certified_6143, True))
    charge_audit = run_path(str(HERE / 'audit_charge.py'))['check']
    assert charge_audit()[0] == 1555
    eighth_large = audit(ROOT+(131071,), 58, 'projection-131071-58.out', results('eight-131071-300k.out'), overrides=results('eight-131071-1300k.out'), children={524287: True})
    eighth_neutral_ledger = results('eight-8191-315k.out')
    eighth_neutral = audit(ROOT+(8191,), 59, 'projection-8191-59.out', eighth_neutral_ledger,
                           overrides=eighth_charge_8191(eighth_neutral_ledger))
    audit(ROOT, 47, '23-31-127-383-wide-47.out', results('seven-p7-350k.out'), results('seven-p7-1600k.out'), {1151: eighth, 6143: eighth_alternate, 8191: eighth_neutral, 131071: eighth_large})
