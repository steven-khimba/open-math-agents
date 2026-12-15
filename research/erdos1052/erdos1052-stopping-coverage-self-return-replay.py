#!/usr/bin/env python3
"""Exact replay for the augmented successor-stopping coverage inequality."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import prod


@dataclass(frozen=True)
class Node:
    prime: int
    cost: int = 0
    self_return: int = 0
    omitted: int = 1
    children: tuple[tuple["Node", int], ...] = ()

    @property
    def leaf(self) -> bool:
        return not self.children and self.cost == 0 and self.self_return == 0


def is_prime_64(n: int) -> bool:
    """Deterministic Miller--Rabin for unsigned 64-bit integers."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def data(node: Node, source: int) -> tuple[int, int, int, int]:
    """Return recursive charge, cost, displayed source return, omission."""
    assert is_prime_64(node.prime)
    if node.leaf:
        return node.prime, 0, 0, 1

    for child, multiplicity in node.children:
        assert multiplicity >= 1
        # A multiply received child is already repeated, so it is a leaf.
        assert multiplicity == 1 or child.leaf
    child_product = prod(
        child.prime**multiplicity for child, multiplicity in node.children
    )
    assert node.cost >= 1
    assert node.self_return >= 0
    assert node.omitted >= 1 and node.omitted % 2 == 1
    assert node.prime + 1 == (
        2**node.cost
        * source**node.self_return
        * node.omitted
        * child_product
    )

    child_rows = [
        data(child, source) + (multiplicity,)
        for child, multiplicity in node.children
    ]
    continued_charge = prod(
        charge**multiplicity
        for charge, _, _, _, multiplicity in child_rows
    )
    charge = min(node.prime, continued_charge)
    # Internal children have multiplicity one.  Repeated leaf children have
    # zero internal data, so these multiplicity factors are harmless.
    cost = node.cost + sum(
        child_cost * multiplicity
        for _, child_cost, _, _, multiplicity in child_rows
    )
    self_return = node.self_return + sum(
        ret * multiplicity for _, _, ret, _, multiplicity in child_rows
    )
    omitted = node.omitted * prod(
        omission**multiplicity
        for _, _, _, omission, multiplicity in child_rows
    )
    lower = Fraction(node.prime, 2**cost * source**self_return * omitted)
    assert charge >= lower
    return charge, cost, self_return, omitted


def exact_source_inequality(
    *,
    source: int,
    exponent: int,
    exterior: int,
    displayed_return: int,
    total_cost: int,
    direct_omission: int = 1,
    internal_omission: int = 1,
    established_output: int = 1,
) -> None:
    """Check equation (9) using integer arithmetic."""
    left = exponent * established_output * (source**exponent + 1)
    right = (
        3
        * exterior
        * 2**total_cost
        * source ** (exterior + displayed_return)
        * direct_omission
        * internal_omission
    )
    assert left < right


def main() -> None:
    # Complete branching subtree below a direct factor of 257^9775404672+1.
    leaf53 = Node(53)
    leaf83 = Node(83)
    leaf2719 = Node(2719)
    leaf19 = Node(19)
    n211 = Node(211, cost=2, children=((leaf53, 1),))
    n331 = Node(331, cost=2, children=((leaf83, 1),))
    n661 = Node(661, cost=1, children=((n331, 1),))
    n1321 = Node(1321, cost=1, children=((n661, 1),))
    n151 = Node(151, cost=3, children=((leaf19, 1),))
    n4831 = Node(4831, cost=5, children=((n151, 1),))
    n9661 = Node(9661, cost=1, children=((n4831, 1),))
    root = Node(
        14643556198657,
        cost=1,
        children=((n211, 1), (n1321, 1), (leaf2719, 1), (n9661, 1)),
    )
    charge, cost, returned, omitted = data(root, 257)
    assert (charge, cost, returned, omitted) == (
        53 * 83 * 2719 * 19,
        16,
        0,
        1,
    )
    assert charge == 227256739
    assert charge >= Fraction(root.prime, 2**16)
    assert pow(257, 9775404672, root.prime) == root.prime - 1

    # N=90: 3^2 -> 5 -> 3.
    row5 = Node(5, cost=1, self_return=1)
    charge90, cost90, return90, omission90 = data(row5, 3)
    assert (charge90, cost90, return90, omission90) == (1, 1, 1, 1)
    exact_source_inequality(
        source=3,
        exponent=2,
        exterior=1,
        displayed_return=1,
        total_cost=2,
    )

    # Wall's repeated group: 5^4 -> 313 -> 157 -> 79 -> 5.
    n79 = Node(79, cost=4, self_return=1)
    n157 = Node(157, cost=1, children=((n79, 1),))
    n313 = Node(313, cost=1, children=((n157, 1),))
    charge_wall, cost_wall, return_wall, omission_wall = data(n313, 5)
    assert (charge_wall, cost_wall, return_wall, omission_wall) == (1, 6, 1, 1)
    exact_source_inequality(
        source=5,
        exponent=4,
        exterior=3,
        displayed_return=1,
        total_cost=7,
    )

    print("stopping-coverage replay: PASS")
    print(f"branch charge={charge}, cost={cost}, lower={root.prime}/{2**cost}")
    print("known groups checked: N=90 and Wall")


if __name__ == "__main__":
    main()
