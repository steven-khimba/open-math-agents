"""Exact structural checks for the two unfactored H2 residual cofactors.

This replay deliberately does not attempt to factor either cofactor.  It
proves compositeness with Fermat witnesses and exhausts the only exponents
for which a prime divisor could have a power-of-two successor under the
known survival congruences.
"""

from __future__ import annotations

import json
import math


Z = 1201
Q32 = int(
    "237199910867727019817106059303946527921442974370489711980590233627"
    "2046324578790126623186132393773"
)
Q47 = int(
    "455634793185430552851315364572260780872144127109932537758963833491"
    "875664036353992396170346246451225060917175745226372484780307295924"
    "3065787601"
)


def fermat_witness(n: int, base: int = 2) -> int:
    """Return a non-one Fermat residue, or fail if ``base`` is no witness."""
    residue = pow(base, n - 1, n)
    if residue == 1:
        raise AssertionError(f"base {base} is not a Fermat witness for {n}")
    return residue


def mersenne_gcd_scan(n: int, exponents: list[int]) -> list[dict[str, int]]:
    """Check exhaustively whether any listed ``2^k-1`` shares a factor."""
    rows = []
    for exponent in exponents:
        divisor = (1 << exponent) - 1
        gcd = math.gcd(n, divisor)
        rows.append({"exponent": exponent, "gcd": gcd})
        if gcd != 1:
            raise AssertionError(
                f"unexpected Mersenne divisor at k={exponent}: gcd={gcd}"
            )
    return rows


def supported_successor_scan(n: int, exponent_cap: int) -> int:
    """Exclude roots whose successor is supported only on ``2`` and ``Z``.

    In H2 every odd prime other than Z is simple.  A surviving successor
    with no new simple child would therefore have the form
    ``r + 1 = 2^a * Z^b``, where ``a >= 1`` and ``0 <= b <= exponent_cap``.
    The value bound ``r <= n`` makes this an exhaustive finite scan.
    """
    checked = 0
    z_power = 1
    for z_exponent in range(exponent_cap + 1):
        two_exponent = 1
        while (1 << two_exponent) * z_power - 1 <= n:
            candidate = (1 << two_exponent) * z_power - 1
            gcd = math.gcd(n, candidate)
            checked += 1
            if gcd != 1:
                raise AssertionError(
                    "unexpected supported-successor root at "
                    f"a={two_exponent}, b={z_exponent}: gcd={gcd}"
                )
            two_exponent += 1
        z_power *= Z
    return checked


def replay() -> dict[str, object]:
    # Exact value identities used by the partial-factor certificates.
    assert Z**32 + 3 == 148 * Q32
    assert Z**47 + 1 == 2 * 601 * Q47
    assert (Z**47 + 1) // (Z + 1) == Q47  # Phi_94(Z), since 47 is prime.

    # These are elementary, independently replayable compositeness proofs.
    witnesses = {
        "32": fermat_witness(Q32),
        "47": fermat_witness(Q47),
    }

    # For q32, survival forces each prime factor r to be 1 mod 3.  If
    # r+1=2^k, then k is odd.  The size bound gives k <= bit_length(q32).
    q32_exponents = list(range(1, Q32.bit_length() + 1, 2))

    # For q47, ord_r(1201)=94 and survival forces r=1 mod 3.  If
    # r=2^k-1, then 47 | 2^(k-1)-1 and k is odd.  Since ord_47(2)=23,
    # k=1 mod 46.  The list below exhausts the size bound.
    assert pow(2, 23, 47) == 1
    assert all(pow(2, d, 47) != 1 for d in (1,))
    q47_exponents = list(range(1, Q47.bit_length() + 1, 46))

    scans = {
        "32": mersenne_gcd_scan(Q32, q32_exponents),
        "47": mersenne_gcd_scan(Q47, q47_exponents),
    }
    supported_successors = {
        "32": supported_successor_scan(Q32, 32),
        "47": supported_successor_scan(Q47, 47),
    }
    return {
        "schema_version": 1,
        "z": Z,
        "targets": {
            "32": {
                "cofactor": str(Q32),
                "bits": Q32.bit_length(),
                "fermat_base": 2,
                "fermat_residue": str(witnesses["32"]),
                "mersenne_exponent_condition": "k odd",
                "mersenne_candidates_checked": len(scans["32"]),
                "mersenne_exponents": q32_exponents,
                "all_mersenne_gcds_one": True,
                "supported_successor_candidates_checked": supported_successors["32"],
                "all_supported_successor_gcds_one": True,
            },
            "47": {
                "cofactor": str(Q47),
                "bits": Q47.bit_length(),
                "fermat_base": 2,
                "fermat_residue": str(witnesses["47"]),
                "order_47_of_2": 23,
                "mersenne_exponent_condition": "k = 1 mod 46",
                "mersenne_candidates_checked": len(scans["47"]),
                "mersenne_exponents": q47_exponents,
                "all_mersenne_gcds_one": True,
                "supported_successor_candidates_checked": supported_successors["47"],
                "all_supported_successor_gcds_one": True,
            },
        },
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
