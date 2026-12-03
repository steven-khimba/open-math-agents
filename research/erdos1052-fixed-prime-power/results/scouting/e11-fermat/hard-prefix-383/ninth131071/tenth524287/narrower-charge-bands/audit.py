"""Check narrower menus and two-sided fixed continuations for tenth leaf 524287."""

import argparse
from fractions import Fraction
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).parent
SHARED = run_path(str(ROOT.parents[1] / "audit.py"))
LEAVES = (*SHARED["LEAVES"], 524287)
FIXED = {*SHARED["FIXED"], 524287}
MENU_CAP = 3_300_000
FIXED_CAP = 2_300_000
STAGES = {52: (58, 705, 541, 2_539_355), 48: (54, 2_165, 1_249, 1_920_461)}


def audit(checker_dir, work_dir, bits, menu_only):
    ceiling, menu_count, candidate_count, expected_menu_nodes = STAGES[bits]
    floor = bits + 2
    proved = SHARED["proved"]
    replay = SHARED["replay"]
    assert Fraction(1, 2**117) + Fraction(6, 2**(floor+1) - 1) < Fraction(1, 2**bits)
    labels = set()
    menu_nodes = 0
    for shard in range(4):
        ledger = (ROOT / f"menu{bits}-{shard}.out").read_text().splitlines()
        proved(ledger[-1], MENU_CAP, 8_985)
        menu_nodes += int(ledger[-1].split()[1].removeprefix("nodes="))
        for row in ledger[:-1]:
            marker, label, gain = row.split()
            assert marker == "menu" and gain.startswith("rho=")
            assert 2 - Fraction(1, 2**bits) < Fraction(gain[4:]) < 2
            assert 20 <= int(label) < 2**64
            labels.add(int(label))
        if checker_dir:
            assert replay(checker_dir, "menu64", bits, MENU_CAP, 15, 4, shard,
                          leaves=LEAVES) == ledger
    assert len(labels) == menu_count and menu_nodes == expected_menu_nodes
    pending = {label for label in labels if label < 2**ceiling}
    assert len(pending) == candidate_count
    subtrees = SHARED["verify_subtrees"](pending, fixed=FIXED, directory=ROOT)
    if menu_only:
        print(f"Bit {bits}: {menu_count:,} labels, {candidate_count:,} below 2^{ceiling}, "
              f"{menu_nodes:,} menu nodes and verified fixed subtrees.")
        return
    second_menu = work_dir / f"menu{bits}-below{ceiling}.txt"
    second_menu.write_text("".join(f"{label}\n" for label in sorted(pending)))
    continuation_nodes = 0
    for row in (ROOT / f"fixed{floor}.out").read_text().splitlines():
        label, result = row.split(maxsplit=1)
        label = int(label)
        pending.remove(label)
        proved(result, FIXED_CAP, 0)
        continuation_nodes += int(result.split()[1].removeprefix("nodes="))
        if checker_dir:
            settings = dict(E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
                            E11_SECOND_CHARGED_MIN_BITS=str(floor),
                            E11_CHARGED_NONLEAF_MAX_BITS=str(ceiling),
                            E11_REQUIRED_CHARGED_SUBTREE=",".join(map(str, subtrees[label])))
            if label >= 2**floor:
                settings["E11_SECOND_CHARGED_MENU"] = str(second_menu)
            assert replay(checker_dir, "fixed-two-sided", 117, FIXED_CAP, 0, 1, 0,
                          leaves=LEAVES, **settings) == [result]
    assert not pending
    print(f"q < 2^{floor}. Menu: {menu_nodes:,} nodes. Fixed: {continuation_nodes:,} nodes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    parser.add_argument("--bits", type=int, choices=STAGES, default=52)
    parser.add_argument("--menu-only", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as work_dir:
        audit(args.checker_dir, Path(work_dir), args.bits, args.menu_only)
