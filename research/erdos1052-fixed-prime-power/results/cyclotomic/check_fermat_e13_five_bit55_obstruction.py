"""Check the exact five-leaf support in the wider bit-55 interval."""

from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, prod
from pathlib import Path

CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
source = Path(__file__).with_name("fermat-e13-five-bit55-obstruction.json")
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
assert sorted(p for p, (_, _, children) in ordinary.items() if not children) == [11,31,47,8191,131071]
assert sum(charge for _, charge, _ in ordinary.values()) == 8
gain = prod(Fraction(p+1,p) for p in ordinary)
deficit = Fraction(19683,16384) - gain
assert Fraction(1,2**56) < deficit < Fraction(1,2**55)
print("Ordinary vertices", len(ordinary), "primality certificates", len(primality), "deficit", deficit)
