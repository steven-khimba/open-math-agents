#!/usr/bin/env python3
"""Check exact cofactor identities and two real successor-layer examples."""

from math import isqrt, prod


def valuation(value, prime):
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def check_prime(value):
    assert value > 1 and all(value % d for d in range(2, isqrt(value) + 1))


def check_cofactors():
    # The last example lifts the forward multiplicity by a factor of p.
    for prime, exponent, recipient, multiplicity in ((5, 4, 313, 1),
                                                      (3, 8, 17, 1),
                                                      (7, 2, 5, 2),
                                                      (3, 50, 5, 3)):
        power = recipient**multiplicity
        assert valuation(prime**exponent + 1, recipient) == multiplicity
        cofactor = (prime**exponent + 1) // power
        baseline = valuation(cofactor**(prime - 1) - 1, prime)
        assert baseline < exponent
        assert baseline == (
            valuation(recipient**(prime - 1) - 1, prime) + valuation(multiplicity, prime)
        )

    for exponent in range(1, 41):
        assert min(4, valuation(313**exponent + 1, 5)) == min(
            4, valuation(2**exponent + 1, 5)
        )

    # Wall's 313 -> 157 -> 79 path from source row 5^4.
    assert 5**4 + 1 == 2 * 313
    assert 313 + 1 == 2 * 157 and 157 + 1 == 2 * 79
    assert 313 == 4 * 79 - 3
    assert 79 + 1 == 2**4 * 5 and (2 * (4 + 3) + 1) % 5 == 0


def check_layer(source, exponent, roots, rows, expected, direct=()):
    for base in (source, *rows):
        check_prime(base)
    layer = (source**exponent + 1) // 2
    direct_product = prod(direct)
    assert layer == direct_product * prod(roots)
    markers = [valuation(transfer - 1, 2) for transfer in direct]
    visited = set()
    return_costs = []

    def baseline(base, upstream_cost):
        assert base not in visited
        visited.add(base)
        cost, transfers, children = rows[base]
        assert base + 1 == 2**cost * prod(transfers) * prod(children)
        assert valuation(base + 1, 2) == cost
        path_cost = upstream_cost + cost
        markers.extend(path_cost + valuation(transfer - 1, 2) for transfer in transfers)
        if any(transfer % source == 0 for transfer in transfers):
            return_costs.append(path_cost)
        return 2**cost * prod(baseline(child, path_cost) for child in children) - 1

    structural = prod(baseline(root, 0) for root in roots)
    assert visited == set(rows)
    if structural > 1:
        markers.append(valuation(structural - 1, 2))
    phase = valuation(layer - 1, 2)
    minimum = min(markers)
    collision = minimum < phase
    minimum_count = markers.count(minimum)
    assert (phase, minimum, minimum_count) == expected
    assert collision == (minimum_count % 2 == 0)

    cost = sum(row[0] for row in rows.values())
    returned = sum(valuation(transfer, source) for row in rows.values() for transfer in row[1])
    if not collision:
        max_path = max(return_costs, default=0)
        unit = 2**max(0, valuation(exponent, 2) - max_path - 1)
        degree = exponent // unit
        assert source**(degree * returned) <= prod(roots)**(degree - 1) * 3**(degree * cost)

    print(f"{source}^{exponent}: layer valuation {phase}, lowest term {minimum}, "
          f"multiplicity {minimum_count}, exact return {returned}")


if __name__ == "__main__":
    check_cofactors()
    check_layer(3, 8, (17, 193), {
        17: (1, (9,), ()),
        193: (1, (), (97,)),
        97: (1, (49,), ()),
    }, (4, 4, 1))
    check_layer(3, 8, (17,), {17: (1, (9,), ())}, (4, 4, 1), direct=(193,))
    check_layer(7, 4, (1201,), {
        1201: (1, (), (601,)),
        601: (1, (7,), (43,)),
        43: (2, (), (11,)),
        11: (2, (), (3,)),
        3: (2, (), ()),
    }, (4, 3, 2))
