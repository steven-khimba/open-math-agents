"""Check the high-charge exclusions with eighth leaf 8191 and ninth 524287."""

import argparse
from fractions import Fraction
from functools import cache
import json
from math import isqrt, prod
import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).parent
STEM = "leaf-prefix-383-q0-ninth524287-high-charge"
PREFIX = (23, 31, 47, 127, 383, 8191, 524287)
FIXED = {11, 19, *PREFIX}
STAGES = (
    (63, 65, 69, 2, 2_000_000, 2_400_000, "menu"),
    (59, 61, 65, 7, 2_100_000, 1_600_000, "menu"),
    (57, 59, 61, 14, 2_100_000, 1_600_000, "menu"),
    (54, 56, 59, 34, 2_100_000, 1_600_000, "menu-required"),
    (50, 52, 56, 113, 2_300_000, 1_600_000, "menu-required56"),
    (46, 48, 52, 279, 2_200_000, 1_600_000, "menu-required52"),
)
PROVED = re.compile(r"proved nodes=(\d+) splits=0 max_bits=(\d+)")


@cache
def is_prime(value):
    return value == 2 or (
        value >= 3 and value % 2 == 1
        and all(value % div for div in range(3, isqrt(value) + 1, 2))
    )


def required_subtree(root, factors):
    visited = set()

    def walk(label):
        if label in FIXED:
            return
        assert label not in visited
        visited.add(label)
        twos, charge, children = factors[label]
        assert twos >= 1 and charge == int(label == root)
        assert len(children) == len(set(children))
        assert label + 1 == 2**twos * 3**charge * prod(children)
        for child in children:
            assert 5 <= child < label and is_prime(child)
            walk(child)

    walk(root)
    return tuple(sorted(visited))


def checked_result(summary, cap):
    match = PROVED.fullmatch(summary)
    assert match and 1 <= int(match[1]) <= cap


def read_artifact(suffix):
    return (ROOT / f"{STEM}-{suffix}.out").read_text().splitlines()


def run_checker(directory, name, bits, cap, **settings):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SCREEN_PARENTS="1", **settings)
    args = [str((directory / name).resolve()), "e11-fermat",
            *map(str, (bits, cap, 0, 1, 0, *PREFIX))]
    result = subprocess.run(args, env=env, text=True, capture_output=True, check=True)
    return result.stdout.splitlines()


def audit(checker_dir):
    factors = {
        int(label): values for label, values in
        json.loads((ROOT / f"{STEM}-factors.json").read_text()).items()
    }
    for bits, floor, ceiling, count, menu_cap, fixed_cap, executable in STAGES:
        assert Fraction(1, 2**117) + Fraction(6, 2**(floor+1)-1) < Fraction(1, 2**bits)
        menu = read_artifact(f"menu{bits}")
        checked_result(menu[-1], menu_cap)
        labels = set()
        for row in menu[:-1]:
            marker, label, exact_gain = row.split()
            assert marker == "menu" and exact_gain.startswith("rho=")
            number = int(label)
            assert number not in labels
            labels.add(number)
            assert 2 - Fraction(1, 2**bits) < Fraction(exact_gain[4:]) <= 2
        assert len(labels) == count
        if bits <= 54:
            assert max(labels) < 2**ceiling
        if checker_dir:
            assert run_checker(checker_dir, executable, bits, menu_cap) == menu

        seen = set()
        for row in read_artifact(f"fixed{floor}"):
            subtree_argument, summary = row.split(maxsplit=1)
            summary = summary.removeprefix("0 ")
            checked_result(summary, fixed_cap)
            subtree = tuple(map(int, subtree_argument.split(",")))
            label = subtree[-1]
            assert label in labels and label not in seen
            seen.add(label)
            assert subtree == required_subtree(label, factors)
            if checker_dir:
                assert run_checker(
                    checker_dir, "fixed", 117, fixed_cap,
                    E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="57",
                    E11_CHARGED_NONLEAF_MAX_BITS=str(ceiling),
                    E11_SECOND_CHARGED_MIN_BITS=str(floor),
                    E11_REQUIRED_CHARGED_SUBTREE=subtree_argument,
                ) == [summary]
        assert seen == labels
        print(f"bits={bits} checked={count} excluded=[2^{floor},2^{ceiling})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    audit(parser.parse_args().checker_dir)
