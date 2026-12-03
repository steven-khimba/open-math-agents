"""Check the first two gap types of a 13-edge high neutral unary arm."""

from math import gcd

MODULUS = 5 * 7 * 13
# The order of 2 modulo each factor divides 12.
GAPS = (1, 3)


def successor(label, gap):
    return (label + 1) * pow(2, -gap, MODULUS) % MODULUS


sources = {r for r in range(MODULUS) if gcd(r * (r + 1), MODULUS) == 1}
reachable = {r for r in range(MODULUS) if gcd(r, MODULUS) == 1}
for _ in range(11):
    reachable = {r for r in sources if any(successor(r, g) in reachable for g in GAPS)}

starts = {}
for first in GAPS:
    for second in GAPS:
        starts[first, second] = [r for r in sources
                                 if (child := successor(r, first)) in sources
                                 and successor(child, second) in reachable]
        print(first, second, len(starts[first, second]))
assert not starts[1, 3]
