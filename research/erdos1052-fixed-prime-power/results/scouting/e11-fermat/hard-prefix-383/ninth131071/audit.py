"""Check both high-charge exclusions with eighth leaf 8191 and ninth 131071."""

import argparse
from fractions import Fraction
from functools import cache
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
import re
from runpy import run_path
import subprocess


ROOT = Path(__file__).parent
LEAVES = (23, 31, 47, 127, 383, 8191, 131071)
FIXED = {5, 11, 19, *LEAVES}
PROVED = re.compile(r"proved nodes=(\d+) splits=(\d+) max_bits=(\d+)")
MENU_CAP = 3_900_000
FIXED_CAP = 1_200_000
DIRECT_CAP = 3_600_000
DIRECT_CENSUS = {2147483647: 54_190, 2305843009213693951: 53_907}


def read_data(directory):
    data = json.loads((directory / "factor-certificates.json").read_text())
    shifts = {int(label): tuple((int(p), e) for p, e in factors.items())
              for label, factors in data["shifts"].items()}
    certificates = {
        int(label): (witness, tuple((int(p), e) for p, e in factors.items()))
        for label, (witness, factors) in data["primes"].items()
    }
    return shifts, certificates


def verify_subtrees(labels, fixed=FIXED, directory=ROOT):
    shifts, certificates = read_data(directory)

    @cache
    def prime(p):
        if p <= 100_000:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = certificates[p]
        assert all(2 <= q < p and exponent > 0 for q, exponent in factors)
        assert prod(q**exponent for q, exponent in factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q, _ in factors:
            prime(q)
            assert gcd(pow(witness, (p - 1)//q, p) - 1, p) == 1

    def walk(label, root, visited):
        if label in fixed:
            return
        assert label not in visited
        visited.add(label)
        factors = shifts[label]
        powers = dict(factors)
        assert prod(p**exponent for p, exponent in factors) == label + 1
        assert powers[2] >= 1 and powers.get(3, 0) == int(label == root)
        for p, exponent in factors:
            if p not in (2, 3):
                assert 5 <= p < label and exponent == 1
                prime(p)
                walk(p, root, visited)

    subtrees = {}
    for label in labels:
        visited = set()
        walk(label, label, visited)
        subtrees[label] = tuple(sorted(visited))
    return subtrees


def proved(summary, cap, census):
    result = PROVED.fullmatch(summary)
    assert result and 1 <= int(result[1]) <= cap and int(result[2]) == census


def replay(directory, name, bits, cap, depth, count, shard, leaves=LEAVES, **settings):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SCREEN_PARENTS="1", **settings)
    command = [str((directory / name).resolve()), "e11-fermat",
               *map(str, (bits, cap, depth, count, shard, *leaves))]
    return subprocess.run(command, env=env, text=True, capture_output=True,
                          check=True).stdout.splitlines()


def audit(checker_dir):
    assert Fraction(1, 2**117) + Fraction(6, 2**65 - 1) < Fraction(1, 2**62)
    labels = set()
    for shard in range(4):
        ledger = (ROOT / f"menu62-{shard}.out").read_text().splitlines()
        proved(ledger[-1], MENU_CAP, 12083)
        for row in ledger[:-1]:
            marker, label, gain = row.split()
            assert marker == "menu" and gain.startswith("rho=")
            assert 2 - Fraction(1, 2**62) < Fraction(gain[4:]) < 2
            assert 20 <= int(label) < 2**71
            labels.add(int(label))
        if checker_dir:
            assert replay(checker_dir, "menu", 62, MENU_CAP, 15, 4, shard) == ledger

    assert len(labels) == 72
    subtrees = verify_subtrees(labels)
    pending = {(label, shape) for label in labels for shape in (1, 2)}
    for row in (ROOT / "fixed64.out").read_text().splitlines():
        label, shape, status, result = row.split(maxsplit=3)
        label, shape = int(label), int(shape)
        assert status == "0" and (label, shape) in pending
        proved(result, FIXED_CAP, 0)
        pending.remove((label, shape))
        if checker_dir:
            assert replay(
                checker_dir, "fixed", 117, FIXED_CAP, 0, 1, 0,
                E11_CHARGE_SHAPE=str(shape), E11_CHARGE_DELETION_BITS="68",
                E11_SECOND_CHARGED_MIN_BITS="64",
                E11_REQUIRED_CHARGED_SUBTREE=",".join(map(str, subtrees[label])),
            ) == [result]
    assert not pending
    print("72 first-charge labels and 144 continuations checked; both charges below 2^64")


def audit_tenth_menu(exact_checker):
    assert Fraction(1, 2**117) + Fraction(6, 2**89) < Fraction(1, 2**86)
    ledger = (ROOT / "exact-nine86.out").read_text().splitlines()
    assert len(ledger) == 4
    for shard, row in enumerate(ledger):
        ordinal, result = row.split(maxsplit=1)
        assert int(ordinal) == shard
        proved(result, 4_600_000, 60_802)
        if exact_checker:
            assert replay(
                exact_checker.parent, exact_checker.name, 86, 4_600_000, 15, 4, shard,
                E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
                E11_CHARGED_NONLEAF_MAX_BITS="64",
            ) == [result]
    mersenne_menu = run_path(str(ROOT.parents[1] / "leaf-prefix-383-q0-eighth-audit.py"))["mersenne_menu"]
    menu = mersenne_menu(19, 89)
    assert menu == {524287, 2147483647, 2305843009213693951}
    print("The incomparable tenth leaf is one of:", *sorted(menu))
    return menu


def audit_tenth_continuations(menu, direct_checker):
    pending = {(leaf, shard) for leaf in DIRECT_CENSUS for shard in range(4)}
    for row in (ROOT / "tenth-direct.out").read_text().splitlines():
        leaf, shard, result = row.split(maxsplit=2)
        leaf, shard = int(leaf), int(shard)
        assert leaf in menu and (leaf, shard) in pending
        pending.remove((leaf, shard))
        proved(result, DIRECT_CAP, DIRECT_CENSUS[leaf])
        if direct_checker:
            settings = dict(E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
                            E11_CHARGED_NONLEAF_MAX_BITS="64")
            assert replay(direct_checker.parent, direct_checker.name, 117, DIRECT_CAP,
                          15, 4, shard, leaves=(*LEAVES, leaf), **settings) == [result]
    assert not pending
    print("Excluded tenth leaves:", *sorted(DIRECT_CENSUS))
    print("Remaining incomparable tenth leaves:", *sorted(menu - DIRECT_CENSUS.keys()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    parser.add_argument("--exact-checker", type=Path)
    parser.add_argument("--direct-checker", type=Path)
    args = parser.parse_args()
    audit(args.checker_dir)
    menu = audit_tenth_menu(args.exact_checker)
    audit_tenth_continuations(menu, args.direct_checker)
