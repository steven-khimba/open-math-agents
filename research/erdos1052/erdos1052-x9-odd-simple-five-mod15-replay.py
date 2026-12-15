#!/usr/bin/env python3
"""Finite replay for the odd simple-five mod-15 signature."""

from __future__ import annotations


def unit_decomposition(value: int) -> tuple[int, int]:
    """Return the unique (epsilon, k) with value=(-1)^epsilon*2^k mod 15."""
    matches = [
        (epsilon, k)
        for epsilon in range(2)
        for k in range(4)
        if ((-1) ** epsilon * pow(2, k, 15)) % 15 == value % 15
    ]
    assert len(matches) == 1
    return matches[0]


def v2(value: int) -> int:
    assert value > 0
    return (value & -value).bit_length() - 1


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return value == divisor
        divisor += 1
    return True


def main() -> None:
    units = {1, 2, 4, 7, 8, 11, 13, 14}
    decomposed = {
        ((-1) ** epsilon * pow(2, k, 15)) % 15
        for epsilon in range(2)
        for k in range(4)
    }
    assert decomposed == units

    allowed = []
    ratios = {}
    for x in units:
        if (x + 1) % 3 and (x + 1) % 5:
            allowed.append(x)
            ratios[x] = ((x + 1) * pow(x, -1, 15)) % 15
    assert sorted(allowed) == [1, 7, 13]
    assert ratios == {1: 2, 7: 14, 13: 8}

    expected = {
        1: (1, 1, (0, 0)),
        5: (11, 11, (1, 2)),
        7: (13, 13, (1, 1)),
        11: (8, 8, (0, 3)),
    }
    checked = {}
    for a_mod_12, (want_s, want_rhs, want_decomp) in expected.items():
        numerator_mod_45 = (pow(2, a_mod_12, 45) + 1) % 45
        assert numerator_mod_45 % 3 == 0
        s_mod_15 = (numerator_mod_45 // 3) % 15
        rhs = pow(2, a_mod_12 - 1, 15) * pow(s_mod_15, -1, 15) % 15
        decomposition = unit_decomposition(rhs)
        assert (s_mod_15, rhs, decomposition) == (
            want_s,
            want_rhs,
            want_decomp,
        )
        checked[a_mod_12] = {
            "S_mod_15": s_mod_15,
            "rhs_mod_15": rhs,
            "n7_mod_2": decomposition[0],
            "n1_plus_3n13_mod_4": decomposition[1],
        }

    # Directly verify (9) for every count residue triple.
    for n1 in range(4):
        for n7 in range(2):
            for n13 in range(4):
                lhs = pow(2, n1, 15) * pow(14, n7, 15) * pow(8, n13, 15) % 15
                epsilon, k = unit_decomposition(lhs)
                assert epsilon == n7
                assert k == (n1 + 3 * n13) % 4

    # If p^e is 7 mod 15, e cannot be even and p is 1 mod 3.
    for p_mod_15 in units:
        for e_mod_4 in range(1, 9):
            if pow(p_mod_15, e_mod_4, 15) == 7:
                assert e_mod_4 % 2 == 1
                assert p_mod_15 % 3 == 1

    # Exact pure residue-7 chain realising the rooted cost identity.
    assert all(is_prime(value) for value in (487, 61, 31))
    assert 487 % 15 == 7
    assert 487 + 1 == 2**3 * 61
    assert 61 + 1 == 2 * 31
    assert 31 + 1 == 2**5
    assert all((value + 1) % 3 and (value + 1) % 5 for value in (487, 61, 31))
    assert v2(487 + 1) + v2(61 + 1) + v2(31 + 1) == (487).bit_length()
    assert (487).bit_length() == 9  # ceil(log_2 487)

    # A repeated residue-7 row need not have high dyadic cost.
    assert pow(37, 5, 15) == 7
    assert v2(37**5 + 1) == 1

    print("odd simple-five mod-15 replay: PASS")
    for phase, data in checked.items():
        print(f"a mod 12 = {phase}: {data}")


if __name__ == "__main__":
    main()
