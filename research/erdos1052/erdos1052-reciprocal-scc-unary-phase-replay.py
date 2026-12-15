"""Exact replay for the unary seed-phase barrier of the reciprocal SCC.

Finite checks support the symbolic argument in the companion note; they do
not search or exclude arbitrary long unary chains.
"""

from collections import Counter
from importlib.machinery import SourceFileLoader
from pathlib import Path

from sympy import factorint, isprime, n_order


DIRECTORY = Path(__file__).parent
ledger = SourceFileLoader(
    "ledger", str(DIRECTORY / "erdos1052-exact-ledger-check.py")
).load_module()

ROWS = {
    3: 14,
    29: 3,
    5: 5,
    271: 1,
    16493: 1,
    17: 1,
    2749: 1,
    11: 1,
    521: 1,
    225503: 1,
}


def v2(value):
    count = 0
    while value % 2 == 0:
        value //= 2
        count += 1
    return count


def replay():
    successors = {
        prime: Counter(factorint(prime**exponent + 1))
        for prime, exponent in ROWS.items()
    }
    supplied = Counter()
    for factors in successors.values():
        supplied.update(
            {prime: valuation for prime, valuation in factors.items() if prime != 2}
        )
    required = Counter(ROWS)
    assert required - supplied == Counter({225503: 1})
    assert not (supplied - required)
    for prime in (3, 5, 17):
        assert supplied[prime] == required[prime]

    assert [n_order(2, prime) for prime in (3, 5, 17)] == [2, 4, 8]
    for d, prime in ((1, 3), (2, 5), (3, 17)):
        order = n_order(2, prime)
        exponent = order // 2
        assert v2(exponent) == d - 1
        assert pow(2, exponent, prime) == prime - 1

    q = 225503
    parent = 2**20 * q - 1
    root = 2 * parent - 1
    assert isprime(q) and isprime(parent) and isprime(root)
    assert parent + 1 == 2**20 * q
    assert root + 1 == 2 * parent
    root_order = n_order(2, root)
    assert root_order == 157638022484
    assert v2(root_order) == 2
    exponent = root_order // 2
    assert exponent % 4 == 2
    assert pow(2, exponent, root) == root - 1
    assert pow(2, exponent, 5) == 4

    # A four-edge terminal tail meeting the lower bound and avoiding every
    # saturated phase.  It is not asserted to connect to q.
    tail = [1531]
    for _ in range(4):
        tail.append(2 * tail[-1] - 1)
    assert tail == [1531, 3061, 6121, 12241, 24481]
    assert all(isprime(prime) for prime in tail)
    tail_root = tail[-1]
    tail_order = n_order(2, tail_root)
    tail_exponent = tail_order // 2
    assert tail_order == 12240 and v2(tail_order) == 4
    assert tail_exponent == 6120
    assert pow(2, tail_exponent, tail_root) == tail_root - 1
    assert pow(2, tail_exponent, tail_root**2) != tail_root**2 - 1
    for prime in ROWS:
        assert pow(2, tail_exponent, prime) != prime - 1
    assert v2(tail_exponent) == 3
    fermat_factor = 2 ** (2**v2(tail_exponent)) + 1
    assert fermat_factor == 257 and isprime(fermat_factor)
    assert fermat_factor % 3 == 2
    assert pow(2, tail_exponent, fermat_factor) == fermat_factor - 1
    assert pow(2, tail_exponent, fermat_factor**2) != fermat_factor**2 - 1
    assert all(fermat_factor % prime == 2 for prime in (3, 5, 17))
    for exponent in range(1, 8):
        assert any(
            pow(fermat_factor, exponent, prime) == prime - 1
            for prime in (3, 5, 17)
        )
    assert all(
        pow(fermat_factor, 8, prime) != prime - 1
        for prime in (3, 5, 17)
    )

    # Symbolic residue cases, sampled for every odd class modulo 32.
    for y in range(3, 64, 4):
        for cost in range(2, 7):
            candidate = 2**cost * y - 1
            assert candidate % 8 == (3 if cost == 2 else 7)
        for k in range(1, 7):
            candidate = 2**k * (y - 1) + 1
            assert v2(candidate - 1) == k + 1
            if k == 1:
                assert candidate % 8 == 5
            else:
                assert candidate % 8 == 1

    print(
        "saturated phases: ord_3=2, ord_5=4, ord_17=8; "
        "binary unary root requires v2(order)>=4 and at least four terminal "
        "cost-one edges"
    )
    print(
        "known root 472914067453 has v2(order)=2, so its seed phase "
        "overfills the saturated 5-column"
    )
    print(
        "sharp phase-only tail: 24481 -> 12241 -> 6121 -> 3061 -> 1531; "
        "a=6120 avoids every saturated block column"
    )
    print(
        "its forced Fermat factor 257 has seed valuation one; avoiding the "
        "saturated 3/5/17 columns requires e_257 divisible by 8"
    )


if __name__ == "__main__":
    replay()
