"""H2 cascade for e >= 19 with algebraic (cyclotomic) factorisation.

For (z, e) with z prime < 1269, e >= 19:  z^e + 1 = prod_{d | 2e, d ∤ e} Phi_d(z).
Prime factors of Phi_d(z) either divide d or are 1 mod d.  We trial-divide
z^e+1 by primes p <= 10^7 with p == 1 (mod 2d) for some d | e, plus all
primes <= 5000; divide out found factors with exact multiplicity; test the
cofactor with sympy isprime (BPSW).  Demands from found factors and from
exact successor factorisations are rigorous lower bounds on the true
demand: over-cap => (z, e) excluded for every a.  If some cofactor or some
successor factorisation is incomplete, the pair is reported as
'not excluded (incomplete)', never as a survivor, unless every needed
factorisation completed.

Usage: python3 h2_large_e.py [emin] [emax]
"""
import sys
import time
from collections import defaultdict
from math import gcd

from sympy import isprime, primerange

import upn

B = 10 ** 7
SMALLP = list(primerange(3, 5000))
TRIAL_SUCC = list(primerange(3, 100000))


def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i * i != n:
                ds.append(n // i)
        i += 1
    return ds


def phi(k):
    from sympy import totient
    return int(totient(k))


_candidate_cache = {}


def candidate_primes(e):
    if e in _candidate_cache:
        return _candidate_cache[e]
    cand = set(SMALLP)
    for d in divisors(e):
        m = 2 * d
        # primes p <= B with p == 1 (mod m): sieve-style scan
        for p in primerange(3, B + 1):
            if p % m == 1:
                cand.add(p)
    out = sorted(cand)
    _candidate_cache[e] = out
    return out


def factor_z_pow_plus_one(z, e, cand):
    """Return (dict prime->exp found rigorously, complete_bool, cofactor)."""
    n = z ** e + 1
    while n % 2 == 0:  # strip the dyadic part (not an odd demand)
        n //= 2
    found = {}
    for p in cand:
        if pow(z, e, p) == p - 1 and n % p == 0:
            while n % p == 0:
                found[p] = found.get(p, 0) + 1
                n //= p
            if n == 1:
                break
    complete = False
    if n == 1:
        complete = True
    elif isprime(n):
        found[n] = found.get(n, 0) + 1
        complete = True
    return found, complete, n


def successor_partial(r):
    """factor odd part of r+1 as far as trial division by primes < 1e5 goes.
    Return (dict found, complete_bool, cofactor)."""
    n = r + 1
    while n % 2 == 0:
        n //= 2
    found = {}
    for p in TRIAL_SUCC:
        if p * p > n:
            break
        while n % p == 0:
            found[p] = found.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n == 1:
        return found, True, 1
    if isprime(n):
        found[n] = found.get(n, 0) + 1
        return found, True, 1
    return found, False, n


def partial_cascade(z, e, cand):
    init, complete_init, _ = factor_z_pow_plus_one(z, e, cand)
    demand = defaultdict(int)
    for r, ee in init.items():
        demand[r] += ee
    complete = complete_init
    seen = set()
    work = [r for r in demand if r != z]
    while work:
        r = work.pop()
        if r in seen:
            continue
        seen.add(r)
        if r <= 10 ** 7:
            succ = upn.successor_odd_factors((r, 1))
        else:
            succ, comp, _ = successor_partial(r)
            complete = complete and comp
        for t, ee in succ.items():
            demand[t] += ee
            if t != z and t not in seen:
                work.append(t)
    bad = {p: d for p, d in demand.items() if d > (e if p == z else 1)}
    # Partial abundance factor from rigorously found forced primes:
    # K_true >= K_partial, so K_partial > 2 also excludes (z, e) for all a.
    from fractions import Fraction as F
    k_partial = F(z ** e + 1, z ** e)
    for p in demand:
        if p != z:
            k_partial *= F(p + 1, p)
    return bad, complete, k_partial


def main():
    emin = int(sys.argv[1]) if len(sys.argv) > 1 else 19
    emax = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for e in range(emin, emax + 1):
        t0 = time.time()
        cand = candidate_primes(e)
        excl = 0
        surv_complete = []
        incomplete = []
        k_excluded = []
        for z in primerange(3, 1269):
            bad, complete, k_partial = partial_cascade(z, e, cand)
            if bad or k_partial > 2:
                excl += 1
                if k_partial > 2 and not bad:
                    k_excluded.append(z)
            elif complete:
                surv_complete.append(z)
            else:
                incomplete.append(z)
        print(f"e={e}: excluded {excl}/204 (K_partial>2 alone: {k_excluded})  "
              f"complete survivors {surv_complete}  "
              f"incomplete {len(incomplete)}: {incomplete}  ({time.time()-t0:.0f}s)",
              flush=True)


if __name__ == "__main__":
    main()
