#!/usr/bin/env python3
"""Exact cyclotomic/Pratt collision families for transfers 5^2 and 11^2.

If an odd transfer is exactly r^2, then every prime q != r occurring as a
factor of 2^a+1 is a simple binary vertex: a repeated q would itself occur
in the transfer.  When r divides q+1, the simple vertex q contributes at
least one r to the transfer.  Thus three distinct such q force r^3 | D,
contradicting D=r^2.

For every a=A*(odd number), the three displayed q below divide 2^a+1.
The checks use only exact integer arithmetic: trial-division primality and
the literal multiplicative order of 2 modulo each small q.

This is conditional on the compressed-supplier ledger described above.  It
does not assert that every a in either congruence class occurs in a unitary
perfect number, nor does it settle general Erdos 1052.
"""

from math import isqrt

if not __debug__:
    raise RuntimeError("Run without Python optimisation")


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def order_of_two(q: int) -> int:
    assert q > 2 and is_prime(q)
    residue, order = 2 % q, 1
    while residue != 1:
        residue = (2 * residue) % q
        order += 1
    return order


# (repeated prime r, A, (d,q) witnesses), where ord_q(2)=2d.
FAMILIES = (
    # a == 42 (mod 84): 29, 1429 and 14449 all divide 2^a+1 and return 5.
    (5, 42, ((14, 29), (42, 1429), (42, 14449))),
    # a == 357 (mod 714): 43, 43691 and 307 all divide 2^a+1 and return 11.
    (11, 357, ((7, 43), (17, 43691), (51, 307))),
)


def verify_family(r: int, A: int, witnesses: tuple[tuple[int, int], ...]) -> None:
    assert len(witnesses) == 3
    primes = set()
    for d, q in witnesses:
        assert q != r and is_prime(q)
        assert order_of_two(q) == 2 * d
        assert pow(2, d, q) == q - 1
        assert (q + 1) % r == 0
        # A/d is odd, so every a=A*(2h+1) is an odd multiple of d.
        assert A % d == 0 and (A // d) % 2 == 1
        primes.add(q)
    assert len(primes) == 3

    # Concrete exact checks across several members; the preceding order proof
    # establishes the same result for every non-negative h.
    for h in range(8):
        a = A * (2 * h + 1)
        for d, q in witnesses:
            assert (a // d) % 2 == 1
            assert pow(2, a, q) == q - 1

    print(f'D={r*r}: a = {A}*(odd), equivalently a == {A} (mod {2*A})')
    print('  forced simple factors and their half-orders:', witnesses)
    print(f'  three distinct successors contain {r}, hence {r}^3 divides D: contradiction.')


def countermodels_to_the_overstrong_claim() -> None:
    """One complete plus-power need not itself create three returns."""
    examples = (
        # 2^14+1=5*29*113; among its primes, only 29 has 5 | q+1.
        (5, 14, (5, 29, 113), 1),
        # 2^7+1=3*43; only 43 has 11 | q+1.
        (11, 7, (3, 43), 1),
        # 2^17+1=3*43691; only 43691 has 11 | q+1.
        (11, 17, (3, 43691), 1),
    )
    for r, a, factors, expected in examples:
        product = 1
        for q in factors:
            assert is_prime(q)
            product *= q
        assert product == 2**a + 1
        returns = sum((q + 1) % r == 0 for q in factors if q != r)
        assert returns == expected
    print('Countermodels checked: a single complete plus-power can have only one r-return.')


def main() -> None:
    for r, A, witnesses in FAMILIES:
        verify_family(r, A, witnesses)
    countermodels_to_the_overstrong_claim()


if __name__ == '__main__':
    main()
