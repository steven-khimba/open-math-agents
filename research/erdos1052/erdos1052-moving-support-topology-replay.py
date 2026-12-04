from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import prod

from sympy import factorint


EXAMPLES = (
    (1, {3: 1}),
    (2, {3: 1, 5: 1}),
    (1, {3: 2, 5: 1}),
    (6, {3: 1, 5: 1, 7: 1, 13: 1}),
    (18, {3: 1, 5: 4, 7: 1, 11: 1, 13: 1, 19: 1, 37: 1, 79: 1, 109: 1, 157: 1, 313: 1}),
)
KINDS = Counter()


@dataclass
class Node:
    value: int
    multiplier: int
    length: int
    children: tuple
    subtree_transfer: int


def odd_part(n):
    return n // (n & -n)


def compress(p, simple):
    candidates = tuple(int(q) for q in factorint(p + 1) if q in simple)
    children = tuple(compress(q, simple) for q in candidates)
    multiplier = (p + 1) // prod(candidates)
    transfer = odd_part(multiplier) * prod(c.subtree_transfer for c in children)
    if len(children) != 1:
        return Node(p, multiplier, 0, children, transfer)
    child = children[0]
    if child.length and child.multiplier == multiplier:
        length = child.length + 1
        children = child.children
    else:
        length = 1
    endpoint = children[0].value
    power = multiplier**length
    assert p == power * endpoint - (power - 1) // (multiplier - 1)
    return Node(p, multiplier, length, children, transfer)


def size(node):
    return 1 + sum(size(child) for child in node.children)


def approximate(node, threshold):
    if node.value < threshold:
        assert node.subtree_transfer <= node.value
        KINDS["low subtree"] += 1
        return Fraction(node.value), 1, node.subtree_transfer, 1
    if not node.length:
        KINDS["ordinary high"] += 1
        parts = [approximate(child, threshold) for child in node.children]
        return (
            node.multiplier * prod(value for value, _, _, _ in parts),
            odd_part(node.multiplier) * prod(kept for _, kept, _, _ in parts),
            prod(omitted for _, _, omitted, _ in parts),
            prod(den for _, _, _, den in parts),
        )
    child = node.children[0]
    power = node.multiplier**node.length
    if node.multiplier >= threshold or child.value >= threshold:
        KINDS["high multiplier or endpoint"] += 1
        value, kept, omitted, den = approximate(child, threshold)
        return power * value, odd_part(power) * kept, omitted, den
    KINDS["small rational correction"] += 1
    denominator = node.multiplier - 1
    approximate_value = power * (child.value - Fraction(1, denominator))
    assert approximate_value == node.value - Fraction(1, denominator)
    return approximate_value, odd_part(power), child.subtree_transfer, denominator


def replay(seed, simple, binary_exponent=None):
    roots = tuple(compress(int(q), simple) for q in factorint(seed) if q in simple)
    direct = seed // prod(root.value for root in roots)
    transfer = direct * prod(root.subtree_transfer for root in roots)
    complexity = sum(size(root) for root in roots)
    for threshold in (2, 4, 8, 12, 35, 100, 1000, 4952, 7000, 100000):
        parts = [approximate(root, threshold) for root in roots]
        approximation = direct * prod(value for value, _, _, _ in parts)
        kept = direct * prod(p for _, p, _, _ in parts)
        omitted = prod(p for _, _, p, _ in parts)
        denominator = prod(p for _, _, _, p in parts)
        assert transfer == kept * omitted
        assert denominator % approximation.denominator == 0
        assert (1 - Fraction(1, threshold))**complexity <= approximation / seed
        assert approximation / seed <= (1 + Fraction(2, threshold))**complexity
        if binary_exponent is not None and approximation == 2**binary_exponent:
            assert denominator % kept == 0


for a, exponents in EXAMPLES:
    replay(2**a + 1, {p for p, e in exponents.items() if e == 1}, a)
replay(199**2 + 1, {19801, 9901, 4951, 619, 5, 31, 3})
replay(271**2 + 1, {36721, 7, 43, 61, 11, 3, 31})
assert set(KINDS) == {
    "low subtree", "ordinary high", "high multiplier or endpoint", "small rational correction"
}
print("Exact compressed replay passed all cases:", dict(KINDS))
