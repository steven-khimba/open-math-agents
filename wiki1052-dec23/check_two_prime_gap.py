"""Small residue check for nonhead powers on the exceptional path."""
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

tests = (5, 11, 13, 19, 37, 29)
assert all(len({pow(2, j, l) for j in range(l-1)}) == l-1 for l in tests)
period = lcm(*(l-1 for l in tests))
residues = {pow(2, j, period) for j in range(12, 24)}
assert {2*x % period for x in residues} == residues
print("joint modulus", period, "exponent residues", sorted(residues))
for r in (5, 17, 257, 65537):
    candidates = set(product(range(1,11), residues, residues))
    sizes = [len(candidates)]
    for l in tests:
        d = (l-1) & (1-l)
        candidates = {(j,a,f) for j,a,f in candidates
                      if pow(1 + 2**j * (pow(r,f,l) - 1), d, l)
                      == pow(1 + pow(2,a,l), d, l)}
        sizes.append(len(candidates))
    print(r, sizes)
    assert not candidates
