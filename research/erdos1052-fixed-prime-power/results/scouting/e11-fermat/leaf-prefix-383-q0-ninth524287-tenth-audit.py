"""Verify the exact-nine partition with ninth leaf 524287."""

import argparse
from fractions import Fraction
from math import isqrt
import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).parent
STEM = "leaf-prefix-383-q0-ninth524287-tenth"
PREFIX = (23, 31, 47, 127, 383, 8191, 524287)
PROVED = re.compile(r"proved nodes=(\d+) splits=(\d+) max_bits=(\d+)")


def run_checker(directory, name, args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="57",
               E11_CHARGED_NONLEAF_MAX_BITS="48", E11_CHARGE_SCREEN_PARENTS="1")
    command = [str((directory / name).resolve()), "e11-fermat", *map(str, args)]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    return result.stdout.strip()


def tenth_leaves():
    result = set()
    for k in range(21, 89, 2):
        if any(k % d == 0 for d in range(2, isqrt(k) + 1)):
            continue
        p = 2**k - 1
        state = 4
        for _ in range(k - 2):
            state = (state*state - 2) % p
        if state == 0:
            result.add(p)
    return result


def audit(checker_dir):
    assert Fraction(1, 2**117) + Fraction(6, 2**89) < Fraction(1, 2**86)
    labels = tenth_leaves()
    assert labels == {2147483647, 2305843009213693951}
    totals = []
    seen = set()
    for row in (ROOT / f"{STEM}-projection.out").read_text().splitlines():
        task, output = row.split(maxsplit=1)
        shard = int(task)
        assert shard in range(4) and shard not in seen
        seen.add(shard)
        result = PROVED.fullmatch(output)
        assert result
        nodes, ordinal_count, _ = map(int, result.groups())
        assert 1 <= nodes <= 2_400_000 and ordinal_count == 78_844
        totals.append(nodes)
        if checker_dir:
            args = (86, 2_400_000, 15, 4, shard, *PREFIX)
            assert run_checker(checker_dir, "exact-nine", args) == output
    assert seen == set(range(4)) and sum(totals) == 7_847_851
    print("Exact-nine projection:", sum(totals), "nodes")
    print("Tenth leaf menu:", *sorted(labels))

    continuations = {}
    for row in (ROOT / f"{STEM}-direct-shards.out").read_text().splitlines():
        label, task, output = row.split(maxsplit=2)
        tenth, shard = int(label), int(task)
        assert tenth in labels and shard in range(4)
        shards = continuations.setdefault(tenth, {})
        assert shard not in shards
        result = PROVED.fullmatch(output)
        assert result
        nodes, ordinal_count, _ = map(int, result.groups())
        assert 1 <= nodes <= 2_700_000
        shards[shard] = (nodes, ordinal_count)
        if checker_dir:
            args = (117, 2_700_000, 15, 4, shard, *PREFIX, tenth)
            assert run_checker(checker_dir, "direct", args) == output

    expected_totals = {2147483647: (74_427, 8_954_043),
                       2305843009213693951: (74_187, 8_182_221)}
    assert set(continuations) == labels
    for tenth, shards in continuations.items():
        assert set(shards) == set(range(4))
        expected_count, expected_nodes = expected_totals[tenth]
        assert {count for _, count in shards.values()} == {expected_count}
        total = sum(nodes for nodes, _ in shards.values())
        assert total == expected_nodes
        print("Excluded tenth leaf:", tenth, "in", total, "nodes")
    print("Both tenth options excluded, closing ninth leaf 524287 with incomparable charges")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    audit(parser.parse_args().checker_dir)
