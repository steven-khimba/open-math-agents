#!/usr/bin/env python3
"""Bounded certificate for the Mersenne--Mersenne return equation.

Scope only. This verifies necessary conditions for
    (r^f + 1)/(r + 1) = p^v,
    p = 2^d - 1, r = 2^z - 1,
with distinct Mersenne primes p,r, odd prime f, odd v, and
f | 2^(d-1)-1, for every prime exponent d <= 127. It does not claim
an exclusion beyond that finite range. The unique local survivor is
then eliminated in the full three-row setting by its q-row.

The structural reduction gives z < d and f = -1 (mod 2^z). Further,
p | (r^f+1)/(r+1) forces ord_p(r)=2f. The code derives the Mersenne
indices using Lucas--Lehmer (rather than a hard-coded index list),
factors every 2^(d-1)-1 exactly, reconstructs the factorizations, and
asks PARI/GP's isprime to certify every displayed factor.

Requirements: Python 3, SymPy (factorint), and gp on PATH.
Run: python3 /private/tmp/1052_cycle_order_scan.py
"""

from __future__ import annotations

import math
import subprocess

from sympy import factorint


LIMIT = 127


def small_prime(n: int) -> bool:
    """Deterministic trial-division primality for the bounded exponents."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def lucas_lehmer(exponent: int) -> bool:
    """Lucas--Lehmer primality test for M_exponent, exponent prime."""
    assert small_prime(exponent)
    if exponent == 2:
        return True
    modulus = (1 << exponent) - 1
    state = 4
    for _ in range(exponent - 2):
        state = (state * state - 2) % modulus
    return state == 0


def gp_isprime(values: list[int]) -> None:
    """Certify primality of each supplied integer with PARI/GP."""
    if not values:
        return
    vector = ",".join(map(str, values))
    program = f"v=[{vector}];for(i=1,#v,print(isprime(v[i])))\nquit\n"
    completed = subprocess.run(
        ["gp", "-q"], input=program, text=True, capture_output=True, check=True
    )
    answers = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    assert answers == ["1"] * len(values), (values, completed.stdout, completed.stderr)


def exact_power(value: int, base: int) -> int | None:
    """Return v when value=base^v, otherwise None."""
    exponent = 0
    while value % base == 0:
        value //= base
        exponent += 1
    return exponent if value == 1 else None


def q_row_excludes_local_survivor() -> None:
    """Close (p,r,f,v)=(7,3,3,1) using the remaining q-row.

    Here q=H_e(7) and q+1=2^c*3^t.  Since q=1 modulo 3, t=0.
    Thus q is a Mersenne prime. For e>=3, q>7, so its Mersenne index
    c is an odd prime at least five. Modulo 8, H_e(7)=e and q=-1,
    so e=-1 modulo 8. The equation 7^e+9=2^(c+3), reduced modulo 5,
    then gives c=2 modulo 4, contradicting c odd.
    """
    # e == -1 (mod 8) gives 7^e+9 == 2 (mod 5).
    assert (pow(7, 7, 5) + 9) % 5 == 2
    # 2^n == 2 (mod 5) iff n == 1 (mod 4).
    assert [n for n in range(4) if pow(2, n, 5) == 2] == [1]
    # Hence c+3 == 1 (mod 4), i.e. c == 2 (mod 4), which is even.
    assert (1 - 3) % 4 == 2


def main() -> None:
    prime_exponents = [d for d in range(2, LIMIT + 1) if small_prime(d)]
    mersenne_indices = [d for d in prime_exponents if lucas_lehmer(d)]

    # Lucas--Lehmer certifies M_d once d is prime; GP independently checks it.
    mersenne_primes = {d: (1 << d) - 1 for d in mersenne_indices}
    gp_isprime(list(mersenne_primes.values()))

    factorisations: dict[int, dict[int, int]] = {}
    all_factors: list[int] = []
    for d in mersenne_indices:
        target = (1 << (d - 1)) - 1
        factors = {int(prime): int(power) for prime, power in factorint(target).items()}
        reconstruction = math.prod(prime**power for prime, power in factors.items())
        assert reconstruction == target, (d, factors, reconstruction, target)
        factorisations[d] = factors
        all_factors.extend(factors)
    gp_isprime(all_factors)

    order_survivors: list[tuple[int, int, int]] = []
    local_equation_survivors: list[tuple[int, int, int, int]] = []
    for d in mersenne_indices:
        p = mersenne_primes[d]
        for z in mersenne_indices:
            if z >= d:
                continue
            r = mersenne_primes[z]
            for f in factorisations[d]:
                if f % (1 << z) != (1 << z) - 1:
                    continue
                if pow(r, f, p) != p - 1:
                    continue
                # f is prime and r != -1 mod p, hence ord_p(r)=2f.
                assert r % p != p - 1
                order_survivors.append((d, z, f))
                quotient = (pow(r, f) + 1) // (r + 1)
                v = exact_power(quotient, p)
                if v is not None and v % 2 == 1:
                    local_equation_survivors.append((d, z, f, v))

    assert order_survivors == [(3, 2, 3)], order_survivors
    assert local_equation_survivors == [(3, 2, 3, 1)], local_equation_survivors
    q_row_excludes_local_survivor()

    print(f"scope: prime Mersenne exponents d <= {LIMIT}")
    print("prime exponents checked:", prime_exponents)
    print("Lucas--Lehmer Mersenne indices:", mersenne_indices)
    print("exact factorisations of 2^(d-1)-1 (all displayed factors GP-isprime certified):")
    for d in mersenne_indices:
        print(f"  d={d}: {factorisations[d]}")
    print("order survivors (d,z,f):", order_survivors)
    print("local H_f(r)=p^v survivors (d,z,f,v):", local_equation_survivors)
    print("local survivor: (p,r,f,v)=(7,3,3,1), since (3^3+1)/(3+1)=7.")
    print("The q-row excludes it: q=H_e(7) has q+1=2^c, e=7 (mod 8),")
    print("and 7^e+9=2^(c+3) gives c=2 (mod 4), impossible for odd prime c.")
    print("No conclusion beyond d<=127 is asserted.")


if __name__ == "__main__":
    main()
