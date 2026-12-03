#!/usr/bin/env python3
"""Replay two forbidden gap words by exact arithmetic modulo 11."""

MODULUS = 11


def affine(block):
    """Return a, c for the integer map x -> a*x - c."""
    multiplier, constant = 1, 0
    for gap in block:
        multiplier <<= gap
        constant = (constant << gap) + 1
    return multiplier, constant


def surviving_residues(block):
    """Keep only trajectories avoiding zero at every endpoint."""
    possible = set(range(1, MODULUS))
    counts = [len(possible)]
    for gap in block:
        multiplier = pow(2, gap, MODULUS)
        possible = {(multiplier * residue - 1) % MODULUS for residue in possible}
        possible.discard(0)
        counts.append(len(possible))
    return counts


u, v = (1, 13), (13, 1)
a, c = affine(u)
b, d = affine(v)
assert a == b == 2**14 and c != d
assert (d - c) % MODULUS != 0
for residue in range(MODULUS):
    inverse = (residue + d) * pow(b, -1, MODULUS)
    assert (a * inverse - c) % MODULUS == (residue + d - c) % MODULUS

for word in ((1, 1) + (13,) * 8, u * 5 + v):
    counts = surviving_residues(word)
    assert counts[-1] == 0
    print(word, counts)
