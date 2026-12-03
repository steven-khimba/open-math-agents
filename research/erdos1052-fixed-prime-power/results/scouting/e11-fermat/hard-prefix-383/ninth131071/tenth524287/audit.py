"""Verify the first two improved charged-label bounds for tenth leaf 524287."""

import argparse
from fractions import Fraction
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).parent
SHARED = run_path(str(ROOT.parent / "audit.py"))
LEAVES = (*SHARED["LEAVES"], 524287)
FIXED = {*SHARED["FIXED"], 524287}
MENU_CAP = 2_000_000
FIXED_CAP = 1_300_000


def audit(checker_dir):
    proved = SHARED["proved"]
    replay = SHARED["replay"]
    for bits, ceiling, menu_count, case_count in ((58, 64, 129, 129), (56, 60, 213, 189)):
        lower = bits + 2
        assert Fraction(1, 2**117) + Fraction(6, 2**(lower+1) - 1) < Fraction(1, 2**bits)
        labels = set()
        for shard in range(4):
            ledger = (ROOT / f"menu{bits}-{shard}.out").read_text().splitlines()
            proved(ledger[-1], MENU_CAP, 8_985)
            for row in ledger[:-1]:
                marker, label, gain = row.split()
                assert marker == "menu" and gain.startswith("rho=")
                assert 2 - Fraction(1, 2**bits) < Fraction(gain[4:]) < 2
                assert 20 <= int(label) < 2**64
                labels.add(int(label))
            if checker_dir:
                assert replay(checker_dir, "menu64", bits, MENU_CAP, 15, 4, shard,
                              leaves=LEAVES) == ledger

        assert len(labels) == menu_count
        pending = {label for label in labels if label < 2**ceiling}
        assert len(pending) == case_count
        subtrees = SHARED["verify_subtrees"](pending, fixed=FIXED, directory=ROOT)
        for row in (ROOT / f"fixed{lower}.out").read_text().splitlines():
            label, subtree, status, result = row.split(maxsplit=3)
            label = int(label)
            assert status == "0" and label in pending
            pending.remove(label)
            proved(result, FIXED_CAP, 0)
            assert tuple(map(int, subtree.split(","))) == subtrees[label]
            if checker_dir:
                assert replay(
                    checker_dir, "fixed", 117, FIXED_CAP, 0, 1, 0, leaves=LEAVES,
                    E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
                    E11_SECOND_CHARGED_MIN_BITS=str(lower),
                    E11_CHARGED_NONLEAF_MAX_BITS=str(ceiling),
                    E11_REQUIRED_CHARGED_SUBTREE=subtree,
                ) == [result]
        assert not pending
        print(f"Excluded charged labels in [2^{lower}, 2^{ceiling}) with {case_count} full continuations")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    audit(parser.parse_args().checker_dir)
