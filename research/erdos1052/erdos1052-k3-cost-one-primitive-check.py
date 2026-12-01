#!/usr/bin/env python3
"""Replay the T=25 ledger and a bounded K=3 sanity search.

The search is deliberately finite and is not a proof of the general
classification.  It checks

* prime supplier bases p < 150;
* odd supplier exponents 3 <= e <= 11;
* prime third bases r < 150;
* third-row exponents 2 <= f <= 12.

The simple high-cost base q is not size-bounded: every prime factor of
p**e+1 is considered.  SymPy supplies integer factorisation and primality checks for this
replay; the bounded search is diagnostic, not a formal certificate.
"""

from fractions import Fraction

from sympy import factorint, primerange


def v2(value):
    result = 0
    while value % 2 == 0:
        value //= 2
        result += 1
    return result


def odd_factors(value):
    factors = factorint(value)
    factors.pop(2, None)
    return factors


def exact_ledger_replay():
    assert 5**3 + 1 == 2 * 3**2 * 7
    assert 7 + 1 == 2**3
    assert 3**2 + 1 == 2 * 5
    assert sum(v2(row + 1) for row in (5**3, 7, 3**2)) == 5
    assert Fraction(126, 125) * Fraction(8, 7) * Fraction(10, 9) == Fraction(32, 25)
    assert (25).bit_length() == 5
    print("Exact local ledger replayed: T=25; rows 5^3, 7, 3^2.")


def bounded_search():
    small_primes = list(primerange(3, 150))
    survivors = []

    for p in small_primes:
        for e in range(3, 12, 2):
            supplier_factors = odd_factors(p**e + 1)
            for q, q_valuation in supplier_factors.items():
                if q_valuation != 1 or q == p:
                    continue
                if v2(q + 1) < 2 or (p + 1) % q == 0:
                    continue

                for r in small_primes:
                    if r in (p, q):
                        continue
                    for f in range(2, 13):
                        rows = {p: e, q: 1, r: f}
                        incoming = {base: 0 for base in rows}
                        closed = True

                        for base, exponent in rows.items():
                            for recipient, valuation in odd_factors(base**exponent + 1).items():
                                if recipient not in incoming:
                                    closed = False
                                    break
                                incoming[recipient] += valuation
                            if not closed:
                                break

                        if not closed or incoming[q] != 1:
                            continue
                        if any(incoming[base] > exponent for base, exponent in rows.items()):
                            continue

                        deficits = {
                            base: exponent - incoming[base]
                            for base, exponent in rows.items()
                        }
                        if deficits[q] != 0:
                            continue

                        transfer = 1
                        for base, exponent in deficits.items():
                            transfer *= base**exponent
                        cost = sum(v2(base**exponent + 1) for base, exponent in rows.items())
                        if transfer.bit_length() != cost:
                            continue

                        survivors.append((p, e, q, r, f, transfer, cost))

    expected = [(5, 3, 7, 3, 2, 25, 5)]
    assert survivors == expected, survivors
    print(
        "Bounded sanity search found only",
        survivors[0],
        "within p,r<150, e<=11, f<=12.",
    )


if __name__ == "__main__":
    exact_ledger_replay()
    bounded_search()
