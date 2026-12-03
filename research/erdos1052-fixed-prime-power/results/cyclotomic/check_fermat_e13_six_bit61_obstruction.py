"""Check the exact six-leaf support in the wider bit-61 interval."""

from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, prod
from pathlib import Path

CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
source = Path(__file__).with_name("fermat-e13-six-bit61-obstruction.json")
data = json.loads(source.read_text())
ordinary = {int(p): record for p, record in data["ordinary"].items()}
primality = {int(p): record for p, record in data["primality"].items()}
seen = set()


@lru_cache(None)
def verify_prime(p):
    if p in (2, 3):
        return
    factors = primality[p]
    assert p > 3 and all(1 < q < p and exponent > 0 for q, exponent, _ in factors)
    assert prod(q**exponent for q, exponent, _ in factors) == p-1
    for q, _, witness in factors:
        verify_prime(q)
        assert pow(witness, p-1, p) == 1
        assert gcd(pow(witness, (p-1)//q, p)-1, p) == 1


def walk(p):
    assert p != 3 and p not in CORE and p not in seen
    seen.add(p)
    verify_prime(p)
    binary, charge, children = ordinary[p]
    assert binary > 0 and charge >= 0
    assert 2**binary * 3**charge * prod(children) == p+1
    for child in children:
        assert child < p
        walk(child)


for root in data["roots"]:
    walk(root)
assert seen == ordinary.keys()
assert sorted(p for p, (_, _, children) in ordinary.items() if not children) == [11,31,47,8191,131071,524287]
assert sum(charge for _, charge, _ in ordinary.values()) == 8
gain = prod(Fraction(p+1,p) for p in ordinary)
deficit = Fraction(19683,16384) - gain
assert Fraction(1,2**62) < deficit < Fraction(1,2**61)
print("Ordinary vertices", len(ordinary), "primality certificates", len(primality), "deficit", deficit)

# A complete Fermat packet at a sufficiently large height reserves
# its ninth charge above the first possible supplier interval.
from itertools import combinations

target = Fraction(19683,16384)
lower_gain = target - Fraction(1,2**70)
roots = data["roots"]
lower_prime = int(gain / deficit) + 1
upper_prime = int(1 + 4*len(roots) / (lower_gain-gain))
assert 2**69 + 1 > upper_prime
assert all(2*p*lower_prime-1 > upper_prime for p in roots)


def not_ruled_out_by_miller_rabin(n):
    odd_part = n - 1
    count = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        count += 1
    for base in (2,3,5,7,11,13,17,19,23,29,31,37):
        residue = pow(base,odd_part,n)
        if residue in (1,n-1):
            continue
        for _ in range(count-1):
            residue = residue*residue % n
            if residue == n-1:
                break
        else:
            return False
    return True


tested = 0
potential = []
for width in range(1,len(roots)+1):
    for subset in combinations(roots,width):
        value = 2*prod(subset)
        while value <= lower_prime:
            value *= 2
        while value-1 <= upper_prime:
            p = value-1
            tested += 1
            if not_ruled_out_by_miller_rabin(p):
                potential.append((p,subset))
            value *= 2
assert potential == [(70328202710046728191,(8584985682378751,))]
assert tested == 25
first = {root:upper_prime+1 for root in roots}
for p,subset in potential:
    for root in subset:
        first[root] = min(first[root],p)
assert gain*prod(Fraction(p+1,p-1) for p in first.values()) < lower_gain
print("First-supplier interval", lower_prime, upper_prime, "tested", tested)
print("Certified obstruction cannot be extended at t>=67 with exactly six leaves")
