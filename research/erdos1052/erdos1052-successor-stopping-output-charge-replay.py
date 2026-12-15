#!/usr/bin/env python3
"""Replay the generic successor-stopping output certificates."""

from dataclasses import dataclass
from math import prod

from sympy import factorint, isprime


SATURATED = {3, 5, 17}
KNOWN_OUTPUT = 3**5 * 29
KNOWN_OUTPUT_ORIGIN = 225_503
PATH_R = 58_652_428_033
PATH_BRANCH = 127
PATH_P = 230_915_071
EXACT_SIMPLE_PATH_ROWS = (
    (PATH_R, 1), (PATH_BRANCH, 1), (PATH_P, 1), (KNOWN_OUTPUT_ORIGIN, 1),
)
RESERVED_PATH_BASES = {
    3, 5, 29, 271, 16_493, 17, 2_749, 11, 521,
    58_652_428_033, 127, 230_915_071, 225_503,
}
EXPECTED_OUTPUT_FLOORS = {
    257: 417_351_579_097_672_722_017_061_507_019_703_690_283_246_146_273_293_639_413,
    65_537: 249_411_866_581_747_144_089_250_549_646_868_424_561_036_869,
}


@dataclass(frozen=True)
class Node:
    prime: int
    children: tuple[tuple["Node", int], ...] = ()


def leaf(prime: int) -> Node:
    return Node(prime)


def chain(*primes: int) -> Node:
    node = leaf(primes[-1])
    for prime in reversed(primes[:-1]):
        node = Node(prime, ((node, 1),))
    return node


def charge(node: Node) -> int:
    if not node.children:
        return node.prime
    child_charge = prod(
        charge(child) ** multiplicity for child, multiplicity in node.children
    )
    return min(node.prime, child_charge)


def walk(node: Node):
    yield node
    for child, _ in node.children:
        yield from walk(child)


def verify_tree(node: Node, source: int) -> None:
    assert node.prime != source
    assert node.prime not in SATURATED
    assert isprime(node.prime)
    successor = factorint(node.prime + 1)
    if not node.children:
        assert SATURATED & successor.keys()
        return
    # A saturated hit would force this row repeated, so it should be a leaf
    # rather than an internal simple-row alternative in the certificate.
    assert not (SATURATED & successor.keys())
    for child, multiplicity in node.children:
        assert multiplicity >= 1
        assert successor.get(child.prime, 0) >= multiplicity
        verify_tree(child, source)


T_TREE = Node(
    14_643_556_198_657,
    (
        (chain(211, 53), 1),
        (chain(1_321, 661, 331, 83), 1),
        (leaf(2_719), 1),
        (chain(9_661, 4_831, 151, 19), 1),
    ),
)

TREES_257 = (
    T_TREE,
    *(leaf(q) for q in (14_081, 19_978_241, 25_724_161, 65_410_049)),
    Node(7_681, ((leaf(23), 1), (leaf(167), 1))),
    Node(23_041, ((leaf(41), 1), (leaf(281), 1))),
    Node(24_882_848_257, ((leaf(41), 1), (leaf(303_449_369), 1))),
)

TREES_65537 = (
    *(leaf(q) for q in (641, 2_689, 21_377, 11_582_209)),
    Node(291_457, ((leaf(2_389), 1),)),
    Node(6_700_417, ((leaf(3_350_209), 1),)),
    Node(9_775_404_673, ((leaf(1_279), 1),)),
    Node(1_182_823_965_313, ((leaf(17_321), 1), (leaf(467_729), 1))),
)

CASES = (
    (257, 9_775_404_672, TREES_257, 27),
    (65_537, 14_663_107_008, TREES_65537, 12),
)


def threshold(source: int, exponent: int, output_floor: int) -> int:
    external = 1
    while 3 * external * source**external <= exponent * output_floor:
        external += 1
    return external


def main() -> None:
    # These factorisations certify the arithmetic of the exact all-simple
    # path hypothesis. They do not assert that a UPN containing it exists.
    assert all(exponent == 1 for _, exponent in EXACT_SIMPLE_PATH_ROWS)
    assert all(isprime(q) for q in (PATH_R, PATH_BRANCH, PATH_P, KNOWN_OUTPUT_ORIGIN))
    assert factorint(PATH_R + 1) == {2: 1, PATH_BRANCH: 1, PATH_P: 1}
    assert factorint(PATH_BRANCH + 1) == {2: 7}
    assert factorint(PATH_P + 1) == {2: 10, KNOWN_OUTPUT_ORIGIN: 1}
    output_successor = factorint(KNOWN_OUTPUT_ORIGIN + 1)
    assert output_successor == {2: 5, 3: 5, 29: 1}
    assert KNOWN_OUTPUT == 3**output_successor[3] * 29**output_successor[29]
    for source, exponent, trees, expected_threshold in CASES:
        assert isprime(source)
        assert source != KNOWN_OUTPUT_ORIGIN
        roots = [tree.prime for tree in trees]
        assert len(roots) == len(set(roots))
        # Each root is a distinct selected direct occurrence in s^e+1.
        assert all((pow(source, exponent, root) + 1) % root == 0 for root in roots)

        internal_labels = []
        leaf_labels = []
        selected_edges = []
        for tree in trees:
            verify_tree(tree, source)
            for node in walk(tree):
                (leaf_labels if not node.children else internal_labels).append(node.prime)
                for child, multiplicity in node.children:
                    selected_edges.append((node.prime, child.prime, multiplicity))

        # Before stopping, physical simple rows are unique and do not occur as
        # leaves. Selected edge occurrences are distinct. Repetition is allowed
        # only at leaves, where incoming valuations add in a repeated column.
        assert len(internal_labels) == len(set(internal_labels))
        assert set(internal_labels).isdisjoint(leaf_labels)
        assert len(selected_edges) == len(set(selected_edges))
        # O_0 is sent by the separate path row 225503. Root transfers are
        # sent by the Fermat source, and descendant transfers by their unique
        # internal labels, so none reuses an O_0 transfer occurrence.
        assert KNOWN_OUTPUT_ORIGIN not in internal_labels
        assert all(parent != KNOWN_OUTPUT_ORIGIN for parent, _, _ in selected_edges)
        assert all(leaf_labels.count(q) == 1 for q in set(leaf_labels) - {41})
        if source == 257:
            assert leaf_labels.count(41) == 2
            assert sum(
                multiplicity
                for _, child, multiplicity in selected_edges
                if child == 41
            ) == 2
        else:
            assert len(leaf_labels) == len(set(leaf_labels))

        forest_charge = prod(map(charge, trees))
        output_floor = KNOWN_OUTPUT * forest_charge
        assert set(internal_labels + leaf_labels).isdisjoint(RESERVED_PATH_BASES)
        assert output_floor == EXPECTED_OUTPUT_FLOORS[source]
        assert threshold(source, exponent, output_floor) == expected_threshold
        assert 3 * (expected_threshold - 1) * source ** (expected_threshold - 1) \
            <= exponent * output_floor
        assert exponent * output_floor < 3 * expected_threshold * source**expected_threshold

    assert charge(T_TREE) == 53 * 83 * 2_719 * 19
    print("successor-stopping certificates passed: H_257 >= 27, H_65537 >= 12")


if __name__ == "__main__":
    main()
