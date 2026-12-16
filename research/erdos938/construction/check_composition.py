#!/usr/bin/env python3
"""Exact symbolic checks for the Pell-composition obstruction."""

import sympy as sp


T = sp.symbols("T", positive=True, integer=True)


def pell_polynomial(index: int) -> sp.Expr:
    """Normalised real part of (T + sqrt(T^2 - 2))^index."""
    assert index >= 1 and index % 2 == 1
    return sp.expand(
        sum(
            sp.binomial(index, 2 * j)
            * T ** (index - 2 * j)
            * (T * T - 2) ** j
            for j in range(index // 2 + 1)
        )
        / 2 ** ((index - 1) // 2)
    )


def polynomial_part_at_infinity(expr: sp.Expr, precision: int) -> sp.Expr:
    series = sp.series(expr, T, sp.oo, precision).removeO().expand()
    return sp.expand(
        sum(
            (
                term
                for term in sp.Add.make_args(series)
                if term.as_powers_dict().get(T, 0) >= 0
            ),
            sp.Integer(0),
        )
    )


def check_seventh_index() -> None:
    p7 = pell_polynomial(7)
    a = 8 * T**4 - 16 * T**2 + 1
    b = T**2 - 1
    remainder = sp.factor(p7**2 - a**2 * b**3)
    expected = 7 * T**6 - 21 * T**4 + 14 * T**2 + 1
    assert sp.expand(remainder - expected) == 0

    upper_slack = sp.expand(4 * p7 - 4 - expected)
    expected_slack = sp.expand(
        T**5 * (32 * T**2 - 7 * T - 112)
        + 7 * T**2 * (3 * T**2 - 2)
        + 28 * T * (4 * T**2 - 1)
        - 5
    )
    assert sp.expand(upper_slack - expected_slack) == 0
    assert expected.subs(T, 2) > 0
    assert upper_slack.subs(T, 2) > 0


def search_direct_analogues(limit: int = 33) -> list[tuple[int, int]]:
    """Find integral favourable A(T)^2 (T^2-1)^e candidates."""
    hits: list[tuple[int, int]] = []
    for index in range(3, limit + 1, 2):
        p = pell_polynomial(index)
        for exponent in range(3, index + 1, 2):
            quotient = p / (T * T - 1) ** sp.Rational(exponent, 2)
            a = polynomial_part_at_infinity(quotient, index + 5)
            if a == 0:
                continue
            denominator = sp.Poly(a, T).clear_denoms()[0]
            difference = sp.series(
                p - a * (T * T - 1) ** sp.Rational(exponent, 2),
                T,
                sp.oo,
                2,
            ).removeO().expand()
            terms = sp.Add.make_args(difference)
            leading_power = max(
                term.as_powers_dict().get(T, 0) for term in terms
            )
            leading_coefficient = sp.simplify(
                sum(
                    term / T**leading_power
                    for term in terms
                    if term.as_powers_dict().get(T, 0) == leading_power
                )
            )
            if (
                leading_power < 0
                and leading_coefficient > 0
                and denominator == 1
            ):
                hits.append((index, exponent))
    return hits


if __name__ == "__main__":
    check_seventh_index()
    hits = search_direct_analogues()
    assert hits == [(7, 3)]
    print("seventh-index identity checked")
    print("integral favourable direct analogues through index 33:", hits)
