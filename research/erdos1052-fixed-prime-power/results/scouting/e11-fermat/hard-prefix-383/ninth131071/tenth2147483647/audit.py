"""Check descending charge ceilings with ninth 131071 and tenth 2147483647."""

import argparse
from fractions import Fraction
from functools import cache
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).parent
LEAVES = (23, 31, 47, 127, 383, 8191, 131071, 2147483647)
PROVED = re.compile(r"proved nodes=(\d+) splits=(\d+) max_bits=(\d+)")
STAGES = ((60, 64, 16, 6), (56, 62, 46, 15), (50, 58, 147, 87))
MENU_CAP = 2_900_000
FIXED_CAP = 2_300_000


def prime_certifier(data):
    @cache
    def certify(p):
        if p <= 100_000:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = data[str(p)]
        factors = {int(q): exponent for q, exponent in factors.items()}
        assert all(2 <= q < p and exponent > 0 for q, exponent in factors.items())
        assert prod(q**exponent for q, exponent in factors.items()) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in factors:
            certify(q)
            assert gcd(pow(witness, (p - 1)//q, p) - 1, p) == 1

    return certify


def verified_subtree(label, shifts, certify, leaves):
    visited = set()
    fixed = {5, 11, 19, *leaves}

    def descend(p, charge):
        if p in fixed:
            return
        assert p not in visited and p >= 20
        visited.add(p)
        factors = {int(q): exponent for q, exponent in shifts[str(p)].items()}
        assert all(2 <= q < p and exponent > 0 for q, exponent in factors.items())
        assert prod(q**exponent for q, exponent in factors.items()) == p + 1
        assert factors[2] >= 1 and factors.get(3, 0) == charge
        for q, exponent in factors.items():
            if q > 3:
                assert exponent == 1
                certify(q)
                descend(q, 0)

    descend(label, 1)
    return ",".join(map(str, sorted(visited)))


def replay(checker_dir, mode, bits, cap, depth, count, shard, leaves, **options):
    env = {key: value for key, value in os.environ.items() if not key.startswith("E11_")}
    env.update(E11_OPTIONAL_LEAF_CHARGE="0", E11_NONLEAF_POSITIVE_KIND="1",
               E11_CHARGE_SCREEN_PARENTS="1", **options)
    cmd = [str((checker_dir / mode).resolve()), "e11-fermat",
           *map(str, (bits, cap, depth, count, shard, *leaves))]
    result = subprocess.run(cmd, env=env, text=True, capture_output=True, check=True)
    return result.stdout.splitlines()


def prove_result(line, cap, census):
    result = PROVED.fullmatch(line)
    assert result and int(result[2]) == census and 1 <= int(result[1]) <= cap
    return int(result[1])


def audit(checker_dir, *, root=ROOT, leaves=LEAVES, stages=STAGES, census=9634):
    data = json.loads((root / "factor-certificates.json").read_text())
    certify = prime_certifier(data["primes"])
    prior = 64
    for bits, ceiling, menu_count, candidate_count in stages:
        floor = bits + 2
        assert floor < ceiling == prior
        assert Fraction(1, 2**117) + Fraction(6, 2**(floor+1)-1) < Fraction(1, 2**bits)
        labels = set()
        menu_nodes = 0
        for shard in range(4):
            rows = (root / f"menu{bits}-{shard}.out").read_text().splitlines()
            menu_nodes += prove_result(rows[-1], MENU_CAP, census)
            for row in rows[:-1]:
                marker, label, gain = row.split()
                assert marker == "menu" and gain.startswith("rho=")
                assert 2 - Fraction(1, 2**bits) < Fraction(gain[4:]) < 2
                assert 20 <= int(label) < 2**71
                labels.add(int(label))
            if checker_dir:
                assert replay(checker_dir, "menu", bits, MENU_CAP, 15, 4, shard, leaves) == rows
        assert len(labels) == menu_count
        pending = {label for label in labels if label < 2**ceiling}
        assert len(pending) == candidate_count
        fixed_nodes = 0
        for row in (root / f"fixed{floor}.out").read_text().splitlines():
            label, line = row.split(maxsplit=1)
            label = int(label)
            pending.remove(label)
            subtree = verified_subtree(label, data["shifts"], certify, leaves)
            fixed_nodes += prove_result(line, FIXED_CAP, 0)
            if checker_dir:
                assert replay(checker_dir, "fixed", 117, FIXED_CAP, 0, 1, 0, leaves,
                              E11_CHARGE_SHAPE="2", E11_CHARGE_DELETION_BITS="68",
                              E11_SECOND_CHARGED_MIN_BITS=str(floor),
                              E11_CHARGED_NONLEAF_MAX_BITS=str(ceiling),
                              E11_REQUIRED_CHARGED_SUBTREE=subtree) == [line]
        assert not pending
        print(f"q < 2^{floor}. Menu: {menu_nodes:,} nodes. Fixed: {fixed_nodes:,} nodes.")
        prior = floor


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    audit(parser.parse_args().checker_dir)
