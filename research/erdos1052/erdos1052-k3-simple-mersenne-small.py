#!/usr/bin/env python3
"""Exact local classification for the B=0, simple-third-row Mersenne case.

Assumptions supplied by the reductions (not proved here):

  p = 2^d - 1 is a Mersenne prime; e >= 3 is prime;
  q = (p^e + 1)/(p + 1) is prime;
  q + 1 = 2^c r, r + 1 = 2^z p^v;
  c,z >= 1; and D = p^(e-v) <= 8193.

This program verifies the finite part of the classification without
probable-prime tests.  It prints the one surviving local tuple.  It does not
claim that the original Erdos problem is solved: the binary forest for D=243
requires the separate certificate cited in the companion note.
"""

from math import isqrt

if not __debug__:
    raise RuntimeError("Run without Python optimisation")


MERSENNE = ((3, 2), (7, 3), (31, 5), (127, 7), (8191, 13))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor <= isqrt(n):
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def power_of_three_exponent(n: int) -> int | None:
    """Return h exactly when n=3^h, otherwise None."""
    h = 0
    while n > 1 and n % 3 == 0:
        h += 1
        n //= 3
    return h if n == 1 else None


def multiplicative_order(a: int, p: int) -> int:
    """Direct exact order calculation for the tiny displayed primes."""
    value = a % p
    order = 1
    while value != 1:
        value = (value * a) % p
        order += 1
    return order


def p_three_candidates() -> list[tuple[int, int, int, int, int, int, int]]:
    """Return (e,v,c,z,q,r,D) candidates for p=3.

    Set k=e-v.  Since D=3^k<=8193, 1<=k<=8.  Eliminating q and r
    gives the exact equation

      3^v (2^(c+z+2)-3^k) = 2^(c+2)+5.                 (*)

    If (*) holds then, since v>=0,
      2^(c+2)(2^z-1) <= 3^k+5.
    This supplies the finite loops for c and z below; no arbitrary cut-off
    is used.
    """
    output = []
    assert 3**8 + 5 < 2**100  # The loops break before their endpoint.
    for k in range(1, 9):
        right_bound = 3**k + 5
        for c in range(1, 100):
            if 2 ** (c + 2) > right_bound:
                break
            for z in range(1, 100):
                if 2 ** (c + 2) * (2**z - 1) > right_bound:
                    break
                delta = 2 ** (c + z + 2) - 3**k
                rhs = 2 ** (c + 2) + 5
                if delta <= 0 or rhs % delta:
                    continue
                v = power_of_three_exponent(rhs // delta)
                if v is None:
                    continue
                e = k + v
                q = (3**e + 1) // 4
                r = 2**z * 3**v - 1
                # Check the original equations, not only their elimination.
                if (e >= 3 and is_prime(e) and is_prime(q) and is_prime(r)
                        and q + 1 == 2**c * r
                        and r + 1 == 2**z * 3**v
                        and (3**(e-v) <= 8193)):
                    output.append((e, v, c, z, q, r, 3**(e-v)))
    return output


def main() -> None:
    # For p>3 and v>0: q=1 mod p, r=-1 mod p, so 2^(c-1)=-1 mod p.
    # But ord_p(2)=d is odd for the displayed Mersenne primes, impossible.
    # For v=0, D=p^e, whence the only p>3 possibility under D<=8193 is
    # p=7,e=3.  It gives q=43 and q+1=4*11 but 11+1 is not a power of two.
    assert all(is_prime(p) and p == 2**d - 1 for p, d in MERSENNE)
    assert all(d % 2 == 1 and multiplicative_order(2, p) == d
               for p, d in MERSENNE if p > 3)
    p7_e3_q = (7**3 + 1) // 8
    assert p7_e3_q == 43
    assert p7_e3_q + 1 == 4 * 11
    assert 11 + 1 != 2**3 and 11 + 1 != 2**4
    assert all(p**3 > 8193 for p, _ in MERSENNE if p >= 31)

    candidates = p_three_candidates()
    assert candidates == [(5, 0, 1, 5, 61, 31, 243)], candidates
    print('local survivor:', candidates[0])
    print('all other a<=13 Mersenne simple-third-row local tuples excluded')


if __name__ == '__main__':
    main()
