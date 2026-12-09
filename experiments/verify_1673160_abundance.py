"""Numerical verification of desk note 1673160 (large simple primes)
on the five known unitary perfect numbers, using upn.KNOWN_UPNS.

Bound:  sum_{simple odd p, p-1 >= Y} log(1+1/p) <= 2 log(2^{a+1} c)/(Y log Y)
where a = v2(n), c = product of full powers of repeated odd primes.
Consequence (Y = p-1): every simple odd prime p <= (2^{a+1} c)^4.
"""
from math import log
import upn

for n in upn.KNOWN_UPNS:
    fac = upn.factorization(n)
    a = fac.get(2, 0)
    c, simple = 1, []
    for p, e in fac.items():
        if p == 2:
            continue
        if e >= 2:
            c *= p ** e
        else:
            simple.append(p)
    assert upn.is_unitary_perfect(n)
    for Y in (10, 100):
        lhs = sum(log(1 + 1 / p) for p in simple if p - 1 >= Y)
        rhs = 2 * log((2 ** (a + 1)) * c) / (Y * log(Y))
        assert lhs <= rhs, (n, Y, lhs, rhs)
        print(f"n={n} a={a} c={c} Y={Y}: LHS={lhs:.12f} <= RHS={rhs:.12f} OK")
    bound = ((2 ** (a + 1)) * c) ** 4
    assert all(p <= bound for p in simple)
    print(f"   simple-prime bound (2^(a+1)c)^4 = {bound}; max simple = {max(simple) if simple else None}")

# negative control: the number quoted in the dispatch prompt is NOT Wall's UPN
bad = 2**13 * 3**3 * 5**2 * 7 * 11 * 13 * 19 * 37 * 73 * 109 * 127 * 337 * 1429 * 5419
assert not upn.is_unitary_perfect(bad)
print("\nprompt-quoted number is not unitary perfect:", upn.factorization(bad))
print("true Wall number:", upn.KNOWN_UPNS[-1], upn.factorization(upn.KNOWN_UPNS[-1]))
print("ALL CHECKS PASS")
