"""Verify continuation splits by exact charge spent on optional leaves."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
from runpy import run_path
import subprocess

ROOT = Path(__file__).parent
CATALOGUE = {
    (23, 31, 71, 127): ('leaf-prefix-charge-71-127.out', 4_000_000, (191, 383, 8191)),
    (23, 31, 47, 383): ('leaf-prefix-charge-47-383.out', 3_000_000, (6143, 8191, 131071, 524287)),
    (23, 31, 47, 127): ('leaf-prefix-charge-47-127.out', 3_200_000, (191, 383, 1151, 6143)),
    (23, 31, 127, 8191): ('leaf-prefix-charge-127-8191.out', 2_800_000, (131071, 524287, 2147483647)),
}
OPEN_MATCHING = ((23, 31, 47, 127), ('leaf-prefix-charge-open-47-127-8191.out', 3_200_000, (8191,)))
TAIL = ((23, 31, 47, 127), ('leaf-prefix-charge-47-127-tail.out', 3_500_000, (131071, 524287)))
PARTITIONS = {
    ((23, 31, 71, 127, 383), 0): ('leaf-prefix-charge-71-127-zero-shards.out', 14587),
    ((23, 31, 47, 383, 6143), 0): ('leaf-prefix-charge-47-383-shards-6143-0.out', 18491),
    ((23, 31, 47, 383, 8191), 0): ('leaf-prefix-charge-47-383-shards-8191-0.out', 67741),
    ((23, 31, 47, 383, 8191), 1): ('leaf-prefix-charge-47-383-shards-8191-1.out', 13429),
    ((23, 31, 127, 8191, 131071), 0): ('leaf-prefix-charge-127-8191-shards-131071-0.out', 42984),
    ((23, 31, 127, 8191, 131071), 1): ('leaf-prefix-charge-127-8191-shards-131071-1.out', 22190),
    ((23, 31, 127, 8191, 524287), 0): ('leaf-prefix-charge-127-8191-shards-524287-0.out', 36387),
    ((23, 31, 47, 127, 191), 0): ('leaf-prefix-charge-47-127-shards-191-0.out', 86728),
    ((23, 31, 47, 127, 191), 1): ('leaf-prefix-charge-47-127-shards-191-1.out', 59658),
    ((23, 31, 47, 127, 6143), 0): ('leaf-prefix-charge-47-127-shards-6143-0.out', 74469),
    ((23, 31, 47, 127, 6143), 1): ('leaf-prefix-charge-47-127-shards-6143-1.out', 15413),
    ((23, 31, 47, 127, 8191), 0): ('leaf-prefix-charge-47-127-shards-8191-0.out', 152680),
    ((23, 31, 47, 127, 8191), 1): ('leaf-prefix-charge-47-127-shards-8191-1.out', 46844),
}
TERMINAL = re.compile(r'(proved|incomplete: node limit) nodes=(\d+) splits=(\d+) max_bits=\d+')
CHARGE = run_path(str(ROOT / 'leaf-prefix-seventh-audit.py'))['leaf_charge']
SOURCE_HASH = 'afb0f3b4bb4f042ac296ba53e1914c867450910d37128193ebed4bdf9b0d0274'


def reproduce(checker, prefix, cost, cap, depth, count, shard, output):
    command = [checker.resolve(), 'e11-fermat', '117',
               *map(str, (cap, depth, count, shard, *prefix))]
    result = subprocess.run(command, env=dict(os.environ, E11_OPTIONAL_LEAF_CHARGE=str(cost)),
                            capture_output=True, text=True, check=True)
    assert result.stdout.strip() == output


def row_result(status, output, cap, complete_splits):
    match = TERMINAL.fullmatch(output)
    assert match
    verdict, steps, splits = match.groups()
    steps, splits = int(steps), int(splits)
    if verdict == 'proved':
        assert status == '0' and 0 < steps <= cap and splits == complete_splits
        return steps
    assert status == '2' and steps == cap + 1 and splits <= complete_splits
    return None


def audit_shards(prefix, cost, ledger, census, checker):
    depth, count, cap = 15, 12, 12_000_000
    seen = set()
    closed = set()
    for line in (ROOT / ledger).read_text().splitlines():
        shard, status, output = line.split(maxsplit=2)
        shard = int(shard)
        assert 0 <= shard < count and shard not in seen
        seen.add(shard)
        steps = row_result(status, output, cap, census)
        if steps is not None:
            closed.add(shard)
            if checker:
                reproduce(checker, prefix, cost, steps, depth, count, shard, output)
    print('charge partition:', *prefix, '|', cost, '|', len(closed), 'of', count)
    return len(closed) == count


def audit(checker, open_checker):
    assert sha256((ROOT / 'hard-prefix-383/eight-tight.cpp').read_bytes()).hexdigest() == SOURCE_HASH
    known = {
        (prefix, cost) for (prefix, cost), (ledger, census) in PARTITIONS.items()
        if audit_shards(prefix, cost, ledger, census, checker)
    }
    catalogues = [(prefix, values, checker) for prefix, values in CATALOGUE.items()]
    catalogues.append((*TAIL, checker))
    catalogues.append((*OPEN_MATCHING, open_checker))
    for head, (file, cap, labels), solver in catalogues:
        seen = set()
        for line in (ROOT / file).read_text().splitlines():
            label, cost, status, output = line.split(maxsplit=3)
            label, cost = int(label), int(cost)
            prefix = (*head, label)
            key = (prefix, cost)
            assert label in labels and 0 <= cost <= 5 - sum(map(CHARGE, prefix)) and key not in seen
            seen.add(key)
            steps = row_result(status, output, cap, 0)
            if steps is not None:
                known.add(key)
                if solver:
                    reproduce(solver, prefix, cost, steps, 0, 1, 0, output)
        for label in labels:
            prefix = (*head, label)
            max_cost = 5 - sum(map(CHARGE, prefix))
            open_costs = [j for j in range(max_cost + 1) if (prefix, j) not in known]
            if open_costs:
                print('unresolved charge:', *prefix, '|', *open_costs)
            else:
                print('first-seven prefix excluded:', *prefix)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    parser.add_argument('--open-checker', type=Path)
    args = parser.parse_args()
    audit(args.checker, args.open_checker)
