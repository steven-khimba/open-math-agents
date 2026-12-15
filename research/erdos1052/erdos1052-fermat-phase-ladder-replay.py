"""Finite replay for the Fermat-phase ladder at m=3.

The companion note contains the symbolic proof.  This script checks the
concrete Fermat-prime phases used by the reciprocal SCC application.
"""

from sympy import factorint, isprime, n_order


FERMAT = [2 ** (2**index) + 1 for index in range(5)]


def v2(value):
    count = 0
    while value % 2 == 0:
        value //= 2
        count += 1
    return count


def replay():
    assert FERMAT == [3, 5, 17, 257, 65537]
    assert all(isprime(value) for value in FERMAT)
    assert [n_order(2, value) for value in FERMAT] == [2, 4, 8, 16, 32]

    # Edge case m=1: y=3 and one cost-one edge give R=5 with d=2.
    # Its minimal seed phase a=2 avoids the sole saturated column 3.
    edge_root = 2 * 3 - 1
    assert edge_root == 5
    assert v2(n_order(2, edge_root)) == 2
    assert pow(2, 2, edge_root) == edge_root - 1
    assert pow(2, 2, 3) != 2

    for high_index in (3, 4):
        high = FERMAT[high_index]
        for low_index in range(3):
            low = FERMAT[low_index]
            assert high % low == 2
            for exponent in range(1, 16):
                hits_column = pow(high, exponent, low) == low - 1
                assert hits_column == (v2(exponent) == low_index)
        assert all(
            pow(high, exponent, FERMAT[low_index]) != FERMAT[low_index] - 1
            for exponent in (8, 16, 24)
            for low_index in range(3)
        )

    # Minimal phases t=3 and t=4 have seed valuation one.
    for phase, fermat in ((8, 257), (16, 65537)):
        assert pow(2, phase, fermat) == fermat - 1
        assert pow(2, phase, fermat**2) != fermat**2 - 1

    # The concrete a=6120 witness has t=3 and the same valuation one.
    exponent = 6120
    assert v2(exponent) == 3
    assert factorint(exponent // 8) == {3: 2, 5: 1, 17: 1}
    assert pow(2, exponent, 257) == 256
    assert pow(2, exponent, 257**2) != 257**2 - 1

    print(
        "Fermat phase ladder m=3: root order valuation >=4; prime next "
        "factors 257 or 65537 require row exponent divisible by 8"
    )


if __name__ == "__main__":
    replay()
