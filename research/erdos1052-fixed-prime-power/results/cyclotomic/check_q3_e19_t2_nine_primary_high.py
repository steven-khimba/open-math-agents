"""Audit the exact-nine high-group ledger and optionally replay its deletion certificates."""

import argparse
import hashlib
from collections import defaultdict
from fractions import Fraction
from math import prod
from pathlib import Path
import subprocess

from check_q3_e19_t2_prime_leaves import CORE, LANE, leaf_charge, path_cap, possible_parents

FULL_DEFICIT = Fraction(1, 2**126)


def replay(checker, row, options, nodes, extension=()):
    if checker is None:
        return
    result = subprocess.run(
        [str(checker.resolve()), "0", "1", str(nodes), *extension],
        input=row + "\n",
        capture_output=True,
        text=True,
        check=True,
    )
    expected = f"closed 0 leaves {options} nodes {nodes}"
    assert result.stdout.splitlines()[0] == expected, (expected, result.stdout)


def check_one_omission(row, indices, bits, reserve):
    for k in indices:
        p, j, cap = row[10 + 3*k : 13 + 3*k]
        assert int(j) == leaf_charge(int(p)) >= reserve
        assert FULL_DEFICIT + LANE * (1 - 1/Fraction(cap)) < Fraction(1, 2**bits)


def check_cuts(row, indices, cuts, checker, fixed_option=False):
    fixed = tuple(map(int, row[1:9]))
    columns = row[:9] + [str(len(indices))]
    for k in indices:
        columns.extend(row[10 + 3*k : 13 + 3*k])
    minimum_leaf = int(row[10 + 3*min(indices)])
    if fixed_option:
        assert len(indices) == 1
        fixed += (minimum_leaf,)
    gain = prod(Fraction(p+1, p) for p in fixed)
    remaining = 12 - sum(map(leaf_charge, fixed))
    low = LANE - FULL_DEFICIT
    visited = set()

    def cover(prefix, active, charge_left, gain):
        bands = cuts[prefix]
        assert bands and gain < low
        visited.add(prefix)
        assert all(a < b and (i == 0 or bands[i-1][1] <= a)
                   for i, (a, b, _) in enumerate(bands))
        top = int(1 + 18 * LANE / (low - gain))
        if not fixed_option:
            assert top < minimum_leaf
        if checker is not None:
            for start, stop, nodes in bands:
                labels = ",".join(map(str, prefix))
                sides = [str(start), str(stop)]
                if fixed_option:
                    suffix = ["prefix-slice", labels] if prefix else []
                    args = [str(checker.resolve()), "0", "1", str(nodes), "0", "1", *suffix, *sides]
                    expected = f"closed fixed 0 0 leaf {minimum_leaf} nodes {nodes}"
                else:
                    args = [str(checker.resolve()), str(nodes), labels or "-", *sides]
                    expected = f"closed leaves {len(indices)} nodes {nodes}"
                result = subprocess.run(
                    args, input=" ".join(columns) + "\n", capture_output=True, text=True, check=True
                )
                assert result.stdout.splitlines()[0] == expected
        moves, _ = possible_parents(
            active, CORE.union(fixed, prefix), (prefix[-1] if prefix else 1) + 1, top, charge_left
        )
        for parent, charge, children in moves:
            if any(start <= parent < stop for start, stop, _ in bands):
                continue
            after = tuple(p for i, p in enumerate(active) if i not in children) + (parent,)
            cover(prefix + (parent,), after, charge_left-charge, gain * Fraction(parent+1, parent))

    cover((), fixed, remaining, gain)
    assert visited == cuts.keys()


def audit(input_path, ledger_path, checker, annuli, optional_cut):
    source = input_path.read_bytes()
    rows = [line.split() for line in source.decode().splitlines()]
    counts = [int(row[9]) for row in rows]
    assert len(rows) == 22258
    expected = {(i, k) for i in range(2800, len(rows)) for k in range(counts[i])}
    excluded = set()
    residual = set()
    group_ids = set()
    projection_groups = set()
    cuts = defaultdict(lambda: defaultdict(list))
    profiles = 0
    outstanding = 0
    for line in ledger_path.read_text().splitlines():
        terms = line.split()
        match terms:
            case ["input", "SHA-256", digest]:
                assert hashlib.sha256(source).hexdigest() == digest
            case ["whole", "group", group, options, nodes, filename]:
                i = int(group)
                assert i not in group_ids and 2800 <= i < len(rows)
                assert int(options) == counts[i] and int(nodes) > 0
                group_ids.add(i)
                excluded.update((i, k) for k in range(counts[i]))
            case ["eight-gap", group, width, charge, options, count]:
                i, bits, reserve, n, nodes = map(int, (group, width, charge, options, count))
                assert i not in projection_groups and n == counts[i]
                projection_groups.add(i)
                check_one_omission(rows[i], range(n), bits, reserve)
                arguments = ("prefix-gap", str(bits), str(reserve))
                replay(checker, " ".join(rows[i]), n, nodes, arguments)
                excluded.update((i, k) for k in range(n))
                profiles += 1
            case ["suffix-gap", group, width, charge, count, indices]:
                i, bits, reserve, nodes = map(int, (group, width, charge, count))
                ks = list(map(int, indices.split(",")))
                assert ks == sorted(set(ks)) and all((i, k) in expected for k in ks)
                check_one_omission(rows[i], ks, bits, reserve)
                arguments = ("prefix-gap", str(bits), str(reserve))
                replay(checker, " ".join(rows[i]), counts[i], nodes, arguments)
                excluded.update((i, k) for k in ks)
                profiles += 1
            case ["seven-gap", "option", group, option, ninth]:
                i, k, p9 = map(int, (group, option, ninth))
                assert outstanding > 0
                assert (i, k) in expected and rows[i][1:8] == retained
                p8 = int(rows[i][8])
                p, j, cap = rows[i][10 + 3*k : 13 + 3*k]
                assert int(p) == p9 and int(j) == leaf_charge(p9)
                assert leaf_charge(p8) + int(j) >= reserve
                gain_cap = path_cap(p8, 6) * Fraction(cap)
                assert FULL_DEFICIT + LANE * (1 - 1/gain_cap) < Fraction(1, 2**bits)
                excluded.add((i, k))
                outstanding -= 1
            case ["seven-gap", profile, width, charge, count, "retained", "7", *tail]:
                assert outstanding == 0
                assert tail[-3] == "0" and tail[-2] == "covered" and len(tail) == 10
                bits, reserve, nodes = map(int, (width, charge, count))
                outstanding = int(tail[-1])
                retained = tail[:7]
                arguments = ("prefix-gap", str(bits), str(reserve))
                replay(checker, "7 " + " ".join(retained) + " 0", 0, nodes, arguments)
                profiles += 1
            case ["narrowed-group", group, options, nodes, indices]:
                i, n, visited = map(int, (group, options, nodes))
                ks = list(map(int, indices.split(",")))
                assert len(set(ks)) == len(ks) == n
                assert all((i, k) in expected for k in ks)
                columns = rows[i][:9] + [str(n)]
                for k in ks:
                    columns.extend(rows[i][10 + 3*k : 13 + 3*k])
                replay(checker, " ".join(columns), n, visited)
                excluded.update((i, k) for k in ks)
            case ["fixed-option", group, index, label, nodes]:
                i, k, p, visited = map(int, (group, index, label, nodes))
                assert (i, k) in expected and p == int(rows[i][10 + 3*k])
                if checker is not None:
                    columns = rows[i][:9] + ["1"] + rows[i][10 + 3*k : 13 + 3*k]
                    result = subprocess.run(
                        [str(checker.resolve()), "0", "1", str(visited), "0", "1"],
                        input=" ".join(columns) + "\n",
                        capture_output=True,
                        text=True,
                        check=True,
                    )
                    expected_line = f"closed fixed 0 0 leaf {p} nodes {visited}"
                    assert result.stdout.splitlines()[0] == expected_line
                excluded.add((i, k))
            case ["combined-annulus", group, options, closed, nodes, indices]:
                i, n, k, visited = map(int, (group, options, closed, nodes))
                ks = list(map(int, indices.split(",")))
                assert len(set(ks)) == len(ks) == k and n == counts[i]
                assert all((i, j) in expected for j in ks)
                if annuli is not None:
                    result = subprocess.run(
                        [str(annuli.resolve()), "0", "1", str(visited)],
                        input=" ".join(rows[i]) + "\n",
                        capture_output=True,
                        text=True,
                        check=True,
                    )
                    lines = result.stdout.splitlines()
                    assert lines[-1] == f"terminal 0 leaves {n} excluded {k} nodes {visited}"
                    actual = [int(x.split()[2]) for x in lines[:-1] if x.startswith("excluded ")]
                    assert actual == ks
                excluded.update((i, j) for j in ks)
            case [kind, group, indices, labels, low, high, nodes] if kind in {"cut-slice", "fixed-cut-slice"}:
                i = int(group)
                ks = tuple(map(int, indices.split(",")))
                assert tuple(sorted(set(ks))) == ks and all((i, k) in expected for k in ks)
                prefix = () if labels == "-" else tuple(map(int, labels.split(",")))
                cuts[i, ks, kind][prefix].append(tuple(map(int, (low, high, nodes))))
            case ["remaining", "group", group, options, indices]:
                i = int(group)
                ks = list(map(int, indices.split(",")))
                assert len(set(ks)) == len(ks) == int(options)
                residual.update((i, k) for k in ks)
    for (i, ks, kind), bands in cuts.items():
        fixed = kind == "fixed-cut-slice"
        check_cuts(rows[i], ks, bands, checker if fixed else optional_cut, fixed_option=fixed)
        excluded.update((i, k) for k in ks)
    assert outstanding == 0 and excluded.isdisjoint(residual)
    assert expected == excluded | residual
    print(
        f"{len(expected)} tuples, {len(excluded)} excluded, {len(residual)} remaining in "
        f"{len({i for i, _ in residual})} groups, {profiles} deletion certificates"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--checker", type=Path)
    parser.add_argument("--annuli", type=Path)
    parser.add_argument("--optional-cut", type=Path)
    arguments = parser.parse_args()
    audit(arguments.input, arguments.ledger, arguments.checker, arguments.annuli, arguments.optional_cut)
