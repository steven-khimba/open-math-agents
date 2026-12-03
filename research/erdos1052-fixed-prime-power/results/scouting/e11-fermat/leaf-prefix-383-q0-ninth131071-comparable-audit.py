"""Verify the comparable-charge replay for prescribed ninth leaf 131071."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).parent
RECEIPTS = ROOT / "leaf-prefix-383-q0-ninth131071-comparable.out"
PREFIX = (23, 31, 47, 127, 383, 8191, 131071)
SHARDS = 4
DEPTH = 15
CENSUS = 76_116
RESULT = re.compile(
    r"(proved|conditional proved|incomplete: node limit) "
    r"nodes=(\d+) splits=(\d+) max_bits=(\d+)"
)


def run_checker(directory, name, shard, cap, skipped, skip_path):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SHAPE="1", E11_CHARGE_DELETION_BITS="68",
               E11_CHARGED_NONLEAF_MAX_BITS="64", E11_CHARGE_SCREEN_PARENTS="1")
    if skipped:
        skip_path.write_text("".join(f"{ordinal}\n" for ordinal in skipped))
        env["E11_SKIP_PROVED_ORDINALS"] = str(skip_path)
    args = [str((directory / name).resolve()), "e11-fermat",
            *map(str, (117, cap, DEPTH, SHARDS, shard, *PREFIX))]
    result = subprocess.run(args, env=env, text=True, capture_output=True)
    return result.returncode, result.stdout.strip()


def audit(checker_dir, skip_path):
    next_pass = [0] * SHARDS
    proved_boundary = [0] * SHARDS
    finished = set()
    initial = set()
    nodes_total = 0
    for row in RECEIPTS.read_text().splitlines():
        variant, task, pass_id, node_cap, output = row.split(maxsplit=4)
        shard, pass_number, cap = map(int, (task, pass_id, node_cap))
        assert 0 <= shard < SHARDS and shard not in finished
        assert pass_number == next_pass[shard]
        assert variant == ("marker" if pass_number else "direct")
        next_pass[shard] += 1
        if not pass_number:
            initial.add(shard)
        skipped = range(shard, proved_boundary[shard], SHARDS)
        result = RESULT.fullmatch(output)
        assert result
        status, nodes, seen, _ = result.groups()
        nodes, seen = int(nodes), int(seen)
        nodes_total += nodes
        if status == "incomplete: node limit":
            assert nodes == cap + 1 and 0 < seen < CENSUS
            assert seen - 1 > proved_boundary[shard]
            # The last reached position may itself have exhausted the cap.
            proved_boundary[shard] = seen - 1
            exit_status = 2
        else:
            assert status == ("conditional proved" if skipped else "proved")
            assert 0 < nodes <= cap and seen == CENSUS
            finished.add(shard)
            exit_status = 0
        if checker_dir:
            assert run_checker(checker_dir, variant, shard, cap, skipped, skip_path) == (
                exit_status, output
            )
    assert finished == initial == set(range(SHARDS))
    print(f"All {SHARDS} comparable-charge shards closed over {CENSUS:,} ordinals")
    print(f"Search nodes across all passes: {nodes_total:,}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    with tempfile.TemporaryDirectory() as temp_dir:
        audit(parser.parse_args().checker_dir, Path(temp_dir) / "skip.txt")
