"""Enumerate and join ordinary prefixes for the two-packet 3^11, 3^13 and 3^19 cases."""

from array import array
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import re
import sys

CORES = {
    11: frozenset((7, 17, 67, 83, 331, 661)),
    13: frozenset((5, 7, 13, 17, 19, 103, 617, 398581)),
    19: frozenset((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917)),
}
LANES = {2: Fraction(9, 8), 4: Fraction(81, 64), 6: Fraction(729, 512), 7: Fraction(2187, 2048)}
ERROR = Fraction(1, 2**126)
SCALE = 1 << 80


def scaled_up(x):
    return (x.numerator * SCALE + x.denominator - 1) // x.denominator


def multiply_up(x, y):
    return (x * y + SCALE - 1) // SCALE


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def local_vertices(core, cutoff):
    least = array("I", range(cutoff + 2))
    for p in range(2, isqrt(cutoff + 1) + 1):
        if least[p] == p:
            for i in range(p*p, cutoff + 2, p):
                least[i] = p

    primes, weights, children, parents = [], [], [], []
    index = {}
    for p in range(5, cutoff + 1, 2):
        if least[p] != p or p in core:
            continue
        odd = p + 1
        while odd % 2 == 0:
            odd //= 2
        charge = 0
        while odd % 3 == 0:
            odd //= 3
            charge += 1
        if charge > 7:
            continue
        kids = []
        while odd > 1:
            q = least[odd]
            if q not in index or odd % (q*q) == 0:
                break
            kids.append(index[q])
            odd //= q
        else:
            index[p] = len(primes)
            for q in kids:
                parents[q].append(len(primes))
            primes.append(p)
            weights.append(charge)
            children.append(sum(1 << q for q in kids))
            parents.append([])
    return primes, weights, children, parents


def eligible_prefixes(vertices, cutoff, lane, capacity):
    primes, weights, children, parents = vertices
    count = len(primes)
    lower, upper = lane-ERROR, lane+ERROR
    caps = [scaled_up(Fraction(p+1, p-1)) for p in primes]
    high_cap = scaled_up(Fraction(cutoff+2, cutoff))
    exponent = 3
    while 2**exponent - 1 <= cutoff:
        exponent += 2
    tail_mass = Fraction(8, 3 * (2**exponent - 2))
    # Additional starts above the cutoff, plus an exact bounded knapsack
    # for possible leaves below it. A continuing open path is counted separately.
    starts = [None] * (count + 1)
    starts[count] = [scaled_up(Fraction(cutoff+2, cutoff)**j / (1-tail_mass))
                     for j in range(capacity + 1)]
    for k in range(count - 1, -1, -1):
        starts[k] = starts[k+1].copy()
        if children[k] == 0:
            for j in range(weights[k], capacity + 1):
                starts[k][j] = max(starts[k][j],
                                   multiply_up(caps[k], starts[k+1][j-weights[k]]))

    @cache
    def continuation(child, k):
        options = parents[child]
        i = bisect_left(options, k)
        return caps[options[i]] if i < len(options) else high_cap

    survivors = set()
    nodes = 0

    def visit(i, free, gain, prefix, budget):
        nonlocal nodes
        nodes += 1
        if gain >= upper:
            return
        left = gain.numerator * lower.denominator
        right = gain.denominator * lower.numerator * SCALE
        opened = tuple(indices(free))
        for k in range(i, count + 1):
            bound = starts[k][budget]
            for q in opened:
                bound = multiply_up(bound, continuation(q, k))
            if left * bound < right:
                return
            if k == count:
                survivors.add(prefix)
                return
            if weights[k] <= budget and children[k] & ~free == 0:
                p = primes[k]
                visit(k+1, (free ^ children[k]) | (1 << k), gain*Fraction(p+1, p),
                      prefix | (1 << k), budget-weights[k])

    visit(0, 0, Fraction(1), 0, capacity)
    print("charge capacity", capacity, "nodes", nodes, "prefixes", len(survivors), flush=True)
    return survivors


def paired_prefixes(first, second):
    indexed = sorted(second)
    hits = {}
    for i, mask in enumerate(indexed):
        for p in indices(mask):
            hits[p] = hits.get(p, 0) | (1 << i)
    allowed = (1 << len(indexed)) - 1
    result = []
    for mask in sorted(first):
        forbidden = 0
        for p in indices(mask):
            forbidden |= hits.get(p, 0)
        if forbidden != allowed:
            result.append(mask)
    return result


def write_prefixes(vertices, masks, capacity, path):
    primes, weights, children, _ = vertices
    with path.open("w") as out:
        for index, mask in enumerate(masks):
            selected = tuple(indices(mask))
            free = mask
            for i in selected:
                free &= ~children[i]
            value = prod(Fraction(primes[i]+1, primes[i]) for i in selected)
            remaining = capacity - sum(weights[i] for i in selected)
            print(index, value, remaining, *(primes[i] for i in indices(free)), file=out)


def build(exponent, cutoff, work, fermat_charge, other_charge):
    vertices = local_vertices(CORES[exponent], cutoff)
    primes, weights, children, _ = vertices
    print("core", exponent, "cutoff", cutoff, "vertices", len(primes), flush=True)
    fermat = eligible_prefixes(vertices, cutoff, LANES[fermat_charge], fermat_charge-1)
    other = eligible_prefixes(vertices, cutoff, LANES[other_charge], other_charge)
    roles = (("F", paired_prefixes(fermat, other), fermat_charge-1),
             ("Q", paired_prefixes(other, fermat), other_charge))
    work.mkdir(parents=True, exist_ok=True)
    (work / "primes").write_text("\n".join(map(str, primes)) + "\n")
    for role, masks, capacity in roles:
        print(role, "prefixes supporting a disjoint pair", len(masks), flush=True)
        write_prefixes(vertices, masks, capacity, work / f"{role}.prefixes")
        with (work / f"{role}.members").open("w") as out:
            for mask in masks:
                print(mask, file=out)


def replayed_survivors(work, role):
    members = [int(line) for line in (work / f"{role}.members").read_text().splitlines()]
    output = (work / f"{role}.continuation").read_text()
    summary = re.search(r"^Range 0 (\d+) visited (\d+) kept (\d+) capped (\d+)$",
                        output, re.MULTILINE)
    assert summary is not None
    stop, nodes, kept, capped = map(int, summary.groups())
    assert stop == len(members)
    surviving_ids = [int(i) for i in re.findall(r"^Kept (\d+) nodes \d+$", output, re.MULTILINE)]
    assert len(set(surviving_ids)) == len(surviving_ids) == kept
    assert all(0 <= i < stop for i in surviving_ids)
    print(role, "continued", stop, "nodes", nodes, "kept", kept, "capped", capped)
    return [members[i] for i in surviving_ids]


def verify(work):
    primes = [int(line) for line in (work / "primes").read_text().splitlines()]
    fermat = replayed_survivors(work, "F")
    other = replayed_survivors(work, "Q")
    collisions = Counter()
    count = 0
    for f in fermat:
        for q in other:
            overlap = f & q
            if overlap:
                collisions[primes[(overlap & -overlap).bit_length()-1]] += 1
            else:
                count += 1
    print("comparisons", len(fermat)*len(other),
          "least common primes", sorted(collisions.items()), "disjoint pairs", count)
    return count == 0


if __name__ == "__main__":
    if sys.argv[1] == "build":
        core = int(sys.argv[2])
        charges = tuple(map(int, sys.argv[5:7])) if len(sys.argv)>5 else {
            13: (7, 2), 19: (7, 7),
        }[core]
        build(core, int(sys.argv[3]), Path(sys.argv[4]), *charges)
    else:
        assert sys.argv[1] == "verify"
        raise SystemExit(0 if verify(Path(sys.argv[2])) else 1)
