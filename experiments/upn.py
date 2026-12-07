"""Exact arithmetic for unitary perfect numbers (Erdos 1052).

A unitary divisor of n is a divisor d with gcd(d, n/d) = 1.  The unitary
divisor sum is multiplicative over prime-power components:

    sigma*(n) = prod_{p^e || n} (p^e + 1).

n is unitary perfect when sigma*(n) = 2n.

This module is deliberately small and dependency-light: SymPy is used only
for integer factorisation and primality testing.  Every function returns
exact integers or Fractions; no floating point is used anywhere.
"""

from __future__ import annotations

from fractions import Fraction
from math import prod
from typing import Iterable

from sympy import factorint, isprime, primerange

__all__ = [
    "factorization",
    "unitary_sigma",
    "abundance",
    "is_unitary_perfect",
    "binary_exponent",
    "odd_components",
    "prime_power_components",
    "component_value",
    "successor",
    "successor_odd_factors",
    "dyadic_cost",
    "odd_part",
    "valuation",
    "valuation_vector",
    "reconstruct",
    "repeated_bases",
    "simple_terminals",
    "boundary_size",
    "check",
    "KNOWN_UPNS",
]


# The five known unitary perfect numbers (OEIS A002827).
KNOWN_UPNS: tuple[int, ...] = (
    6,
    60,
    90,
    87360,
    146361946186458562560000,
)


def factorization(n: int) -> dict[int, int]:
    """Return the prime factorisation of n as {prime: exponent}.

    n must be a positive integer.  SymPy's factorint is exact; for the
    sizes used in these experiments (<= 10^18 in the searches, with larger
    values only for specific factorisations) it is fast enough.
    """
    if n < 1:
        raise ValueError("n must be positive")
    if n == 1:
        return {}
    return {int(p): int(e) for p, e in factorint(n).items()}


def unitary_sigma(n: int) -> int:
    """Compute sigma*(n) = prod (p^e + 1) over p^e || n."""
    return prod(p**e + 1 for p, e in factorization(n).items())


def abundance(n: int) -> Fraction:
    """Return sigma*(n) / n as an exact Fraction."""
    return Fraction(unitary_sigma(n), n)


def is_unitary_perfect(n: int) -> bool:
    """True iff n > 1 and sigma*(n) == 2n."""
    return n > 1 and unitary_sigma(n) == 2 * n


def binary_exponent(n: int) -> int:
    """Return v_2(n)."""
    return factorization(n).get(2, 0)


def odd_components(n: int) -> dict[int, int]:
    """Return {p: e} for odd prime-power components p^e || n."""
    return {p: e for p, e in factorization(n).items() if p != 2}


def prime_power_components(n: int) -> list[tuple[int, int]]:
    """Return the list of (p, e) with p^e || n, sorted by p."""
    return sorted(factorization(n).items())


def component_value(component: tuple[int, int]) -> int:
    """Return p^e for a (p, e) component."""
    p, e = component
    return p**e


def successor(component: tuple[int, int]) -> int:
    """Return p^e + 1, the unitary-successor factor of the component."""
    return component_value(component) + 1


def successor_odd_factors(component: tuple[int, int]) -> dict[int, int]:
    """Return the odd part of p^e + 1 as {prime: exponent}."""
    n = successor(component)
    return {p: e for p, e in factorization(n).items() if p != 2}


def dyadic_cost(component: tuple[int, int]) -> int:
    """Return v_2(p^e + 1), the component's contribution to sum t_i."""
    p, e = component
    if p % 2 == 0:
        raise ValueError("dyadic_cost is for odd components")
    return factorization(p**e + 1).get(2, 0)


def odd_part(n: int) -> int:
    """Return the largest odd divisor of n."""
    while n % 2 == 0:
        n //= 2
    return n


def valuation(n: int, p: int) -> int:
    """Return v_p(n) for a prime p."""
    if p < 2:
        raise ValueError("p must be prime >= 2")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def valuation_vector(n: int, primes: Iterable[int]) -> dict[int, int]:
    """Return {p: v_p(n)} for the supplied primes."""
    return {p: valuation(n, p) for p in primes}


def reconstruct(components: Iterable[tuple[int, int]]) -> int:
    """Multiply a collection of prime-power components into an integer."""
    return prod(p**e for p, e in components)


def repeated_bases(n: int) -> list[int]:
    """Odd prime bases with exponent >= 2 in n."""
    return sorted(p for p, e in factorization(n).items() if p != 2 and e >= 2)


def simple_terminals(n: int) -> list[int]:
    """Simple components (exponent 1) whose successor has no odd factor.

    Such a component is a Mersenne prime.  These are exactly the terminals
    T of the simple-supplier forest.
    """
    return sorted(
        p
        for p, e in factorization(n).items()
        if p != 2 and e == 1 and odd_part(p + 1) == 1
    )


def boundary_size(n: int) -> int:
    """Return K = |R| + |T| for n."""
    return len(repeated_bases(n)) + len(simple_terminals(n))


def check(n: int) -> dict:
    """Return a full certificate for n as a candidate unitary perfect number.

    The "ok" field is the exact check sigma*(n) == 2n.  All other fields are
    descriptive data used by the experiment reports.
    """
    fac = factorization(n)
    sigma = unitary_sigma(n)
    comps = sorted(fac.items())
    return {
        "n": n,
        "factorization": {str(p): e for p, e in comps},
        "components": [[p, e] for p, e in comps],
        "binary_exponent": fac.get(2, 0),
        "odd_component_count": sum(1 for p, _ in comps if p != 2),
        "sigma_star": sigma,
        "twice_n": 2 * n,
        "abundance": str(Fraction(sigma, n)),
        "ok": sigma == 2 * n,
    }


def is_prime(n: int) -> bool:
    """Convenience wrapper around SymPy's exact primality test."""
    return bool(isprime(n))


def primes_up_to(bound: int) -> list[int]:
    """Return all primes <= bound."""
    return [int(p) for p in primerange(2, bound + 1)]


def prime_powers_up_to(bound: int, odd_only: bool = True) -> list[tuple[int, int]]:
    """Return all (p, e), e >= 1, with p^e <= bound.

    If odd_only is true, p runs over odd primes; the binary component is
    handled separately by the exponent a.
    """
    out: list[tuple[int, int]] = []
    for p in primes_up_to(bound):
        if odd_only and p == 2:
            continue
        q = p
        e = 1
        while q <= bound:
            out.append((p, e))
            q *= p
            e += 1
    out.sort(key=lambda pe: (pe[0], pe[1]))
    return out
