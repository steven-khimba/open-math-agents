#!/usr/bin/env python3
"""Replay for phase-forced seed factors and even-repeat certificates."""

from functools import reduce
from math import gcd

from sympy import factorint, n_order
from sympy.ntheory.modular import solve_congruence


def minus_one_phase(p: int) -> tuple[int, int]:
    order = int(n_order(2, p))
    assert order % 2 == 0 and pow(2, order // 2, p) == p - 1
    return order // 2, order


def common_phase(roots: list[int]) -> tuple[int, int]:
    congruences = [minus_one_phase(p) for p in roots]
    solved = solve_congruence(*congruences)
    assert solved is not None
    residue, modulus = map(int, solved)
    residue %= modulus
    return residue or modulus, modulus


def persistent_seed_gcd(residue: int, modulus: int) -> int:
    common = gcd(residue, modulus)
    return 2**common + 1 if modulus // common % 2 == 0 else 1


def verify_gcd_identity() -> None:
    # Exhaust small phase classes independently of the main example.
    for residue in range(1, 21):
        for modulus in range(1, 21):
            expected = persistent_seed_gcd(residue, modulus)
            assert expected == gcd(2**residue + 1, 2**modulus - 1)
            observed = reduce(
                gcd,
                (2 ** (residue + k * modulus) + 1 for k in range(6)),
            )
            assert observed == expected, (residue, modulus, observed, expected)


def main() -> None:
    verify_gcd_identity()

    residue, modulus = common_phase([19, 43])
    assert (residue, modulus) == (63, 126)
    forced_integer = persistent_seed_gcd(residue, modulus)
    factors = {int(p): int(e) for p, e in factorint(forced_integer).items()}
    assert factors == {3: 3, 19: 1, 43: 1, 5419: 1, 77158673929: 1}

    # Existing simple-column suppliers on the two arms.
    suppliers = {5: 19, 11: 43}
    forced_even = {
        q
        for q in factors
        for x, supplier in suppliers.items()
        if q != supplier and q % x == x - 1
    }
    assert forced_even == {5419, 77158673929}

    # Check persistence over many members of the complete phase class.
    for k in range(51):
        seed_exponent = residue + k * modulus
        assert all(pow(2, seed_exponent, q) == q - 1 for q in factors)

    print(f"common phase: a={residue} mod {modulus}")
    print(f"persistent seed gcd: {forced_integer} factors={factors}")
    print(f"forced positive even exponents: {sorted(forced_even)}")
    print("small phase-gcd audit: 400 classes x 6 representatives")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
