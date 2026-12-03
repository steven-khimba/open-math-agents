"""Check the disjoint depth-15 coverage of exact-ten shard one."""

import argparse
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).parent
CENSUS = 49_215
ASSIGNED = set(range(1, CENSUS, 4))
PREFIX = (23, 31, 47, 127, 383, 8191, 131071, 524287)
FINAL = re.compile(r"conditional proved nodes=(\d+) splits=(\d+) max_bits=\d+(?: deferred=(\d+))?")
ORDINAL = re.compile(r"ordinal=(\d+) (proved|deferred) nodes=(\d+)")


def load(name):
    return (ROOT / f"{name}.out").read_text().splitlines()


def ordinal_partition(rows, cap, assigned):
    proved, deferred = set(), set()
    for row in rows:
        event = ORDINAL.fullmatch(row)
        if not event:
            continue
        label, result, nodes = event.groups()
        label, nodes = int(label), int(nodes)
        assert label in assigned and label not in proved and label not in deferred
        if result == "deferred":
            assert nodes == cap + 1
            deferred.add(label)
        else:
            assert 0 <= nodes <= cap
            proved.add(label)
    last = FINAL.fullmatch(rows[-1])
    assert last and int(last[2]) == CENSUS and int(last[3] or 0) == len(deferred)
    return proved, deferred


def replay(checker_dir, mode, cap, local_cap, skipped, scratch, *, record, late):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
               E11_CHARGED_NONLEAF_MAX_BITS="58", E11_CHARGE_SCREEN_PARENTS="1")
    if local_cap:
        env["E11_ORDINAL_NODES"] = str(local_cap)
    if skipped:
        skip = scratch / "skip.txt"
        skip.write_text("".join(f"{ordinal}\n" for ordinal in sorted(skipped)))
        env["E11_SKIP_PROVED_ORDINALS"] = str(skip)
    if record:
        env["E11_LOG_ORDINALS"] = "1"
    if late:
        env["E11_LATE_CHARGED_MAX_BITS"] = "54"
    cmd = [str((checker_dir / mode).resolve()), "e11-fermat",
           *map(str, (86, cap, 15, 4, 1, *PREFIX))]
    result = subprocess.run(cmd, env=env, text=True, capture_output=True)
    return result.returncode, result.stderr.splitlines() + result.stdout.splitlines()


def events(rows):
    return [row for row in rows if ORDINAL.fullmatch(row)] + [rows[-1]]


def audit(checker_dir, scratch):
    initial = load("initial")
    capped = re.fullmatch(r"incomplete: node limit nodes=3400001 splits=(\d+) max_bits=\d+", initial[-1])
    assert capped and int(capped[1]) == 10_138
    first_proved = {position for position in ASSIGNED if position < int(capped[1])-1}
    first_resume = load("first-resume")
    _, outstanding = ordinal_partition(first_resume, 12_000, ASSIGNED-first_proved)
    assert len(outstanding) == 67

    late_resume = load("late-resume")
    solved, still_outstanding = ordinal_partition(late_resume, 180_000, outstanding)
    assert solved | still_outstanding == outstanding
    single = load("last-ordinal")
    assert still_outstanding == {14_409}
    final_solved, final_outstanding = ordinal_partition(single, 1_200_000, still_outstanding)
    assert final_solved == still_outstanding and not final_outstanding
    if checker_dir:
        cases = (
            ("baseline", 3_400_000, 0, set(), False, False, 2, initial),
            ("origins", 8_000_000, 12_000, first_proved, False, False, 0, first_resume),
            ("late", 12_000_000, 180_000, ASSIGNED-outstanding, True, True, 0, late_resume),
            ("late", 1_200_000, 0, ASSIGNED-still_outstanding, True, True, 0, single),
        )
        for mode, cap, local_cap, skip, record, late, code, saved in cases:
            status, rows = replay(checker_dir, mode, cap, local_cap, skip, scratch,
                                  record=record, late=late)
            assert status == code and events(rows) == events(saved)
    print(f"Exact-ten shard 1 closed over census {CENSUS:,}, including all {len(outstanding)} deferred positions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    with TemporaryDirectory() as work_dir:
        audit(parser.parse_args().checker_dir, Path(work_dir))
