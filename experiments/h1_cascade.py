"""Cascade screen for the H1 leaf: unique repeated odd prime z, exponent 2.

H1 (merged PR #241016): {n UPN, some z < 1269 the only repeated odd prime,
factorization z = 2} is finite.

For such an n, every odd prime dividing z^2+1 lies in the support of n and
is != z (gcd(z, z^2+1) = 1), hence simple with v_p(n) = 1.  Its successor
p+1 has odd prime factors also in the support, etc.  Summing the demands
(predecessor valuations from the z-row and forced simple rows) against the
caps v_p(n) = 1 (p != z), v_z(n) = 2 excludes z for EVERY a whenever a
demand exceeds its cap (the binary row 2^a+1 only adds nonnegative demand).

Result: 193 of the 204 primes z < 1269 are excluded for all a.
Survivors: 3, 5, 11, 31, 139, 179, 181, 199, 271, 349, 499.
For every survivor except z = 3 the residual capacity at every forced
prime (and at z) is zero, so 2^a+1 is coprime to z and to all forced primes.
"""
from collections import defaultdict

from sympy import primerange

import upn


def cascade(z):
    demand = defaultdict(int)
    for r, e in upn.factorization(z * z + 1).items():
        if r != 2:
            demand[r] += e
    seen = set()
    work = [r for r in demand if r != z]
    while work:
        r = work.pop()
        if r in seen:
            continue
        seen.add(r)
        for t, e in upn.successor_odd_factors((r, 1)).items():
            demand[t] += e
            if t != z and t not in seen:
                work.append(t)
    bad = {p: d for p, d in demand.items() if d > (2 if p == z else 1)}
    return bad, dict(demand), seen


def main():
    survivors = []
    for z in primerange(3, 1269):
        bad, demand, forced = cascade(z)
        if bad:
            continue
        survivors.append(z)
        resid = {p: (2 if p == z else 1) - d for p, d in demand.items()}
        print(f"z={z}: forced={sorted(forced)} demands={dict(sorted(demand.items()))}")
        print(f"   residual capacities: {resid}")
        if z != 3:
            assert all(v == 0 for v in resid.values())
            assert demand.get(z, 0) == 0
    print(f"\nsurvivors ({len(survivors)}): {survivors}")
    assert survivors == [3, 5, 11, 31, 139, 179, 181, 199, 271, 349, 499]
    # control: n = 90 is the z = 3, exponent-2 example and survives
    assert upn.factorization(90) == {2: 1, 3: 2, 5: 1}
    assert cascade(3)[0] == {}
    print("control n=90 (z=3) survives the cascade: OK")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
