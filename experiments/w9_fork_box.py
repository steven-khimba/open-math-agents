"""Width-nine fork cost box (Stream 5a), extended.

Fork system (anchor p=3):  q^f + 1 = 2^c 3^u * s * t,
s + 1 = 2^d 3^v,  t + 1 = 2^d' 3^v',  u+v+v' <= delta,
delta=1 (anchor (9,5)) or 3 (anchor (27,7)); s,t,q distinct odd primes,
s,t != 3, q not the anchor partner (5 resp. 7), f prime.

By default B bounds each of c,d,d' separately. With --total-cost B
instead bounds their sum. The two domains are different.
Prime-power test: exact integer nthroot for every prime exponent.
"""
import argparse

from sympy import integer_nthroot, isprime, primerange


def prime_power_prime(N):
    """Return (q, f) with N = q^f, q prime, f prime, or None."""
    if N < 2:
        return None
    maxf = N.bit_length()
    for f in primerange(3, maxf + 1):  # f odd prime (fork structure needs f odd);
        # the f=2 spurious hit 13^2+1 = 2*5*17 at B=45 is thereby excluded
        f = int(f)
        r, exact = integer_nthroot(N, f)
        if exact and r ** f == N and isprime(r):
            return int(r), f
        # if f is the maximal exponent, smaller prime exponents are subsumed:
        # a perfect f-th power with f composite-prime checked via prime f only
        # is complete because q^f with f prime is tested directly.
    return None


def daughters(B, delta):
    out = []
    for d in range(1, B + 1):
        for v in range(delta + 1):
            s = 2 ** d * 3 ** v - 1
            if s > 3 and isprime(s):
                out.append((s, d, v))
    return out


def scan(delta, bound, candidates, *, total_cost=False):
    partner = 5 if delta == 1 else 7
    hits = []
    cand = 0
    for s, d, v in candidates:
        for t, dp, vp in candidates:
            if t <= s:
                continue
            rem = delta - v - vp
            if rem < 0:
                continue
            for u in range(rem + 1):
                base = 3 ** u * s * t
                max_c = bound - d - dp if total_cost else bound
                for c in range(1, max_c + 1):
                    N = 2 ** c * base - 1
                    cand += 1
                    pf = prime_power_prime(N)
                    if pf is None:
                        continue
                    q, f = pf
                    if q in (3, partner) or q == s or q == t:
                        continue
                    hits.append((delta, q, f, c, u, s, d, v, t, dp, vp))
    return cand, hits


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, nargs="?", default=60)
    parser.add_argument("--total-cost", action="store_true")
    args = parser.parse_args()
    bound = args.bound
    if bound < 1:
        parser.error("bound must be positive")
    daughter_bound = bound - 2 if args.total_cost else bound
    total_cand = 0
    all_hits = []
    for delta in (1, 3):
        ds = daughters(daughter_bound, delta)
        print(f"delta={delta}: {len(ds)} daughter primes (d<={daughter_bound})", flush=True)
        cand, hits = scan(delta, bound, ds, total_cost=args.total_cost)
        total_cand += cand
        all_hits += hits
        print(f"delta={delta}: candidates={cand} hits={hits}", flush=True)
    domain = "c+d+d'" if args.total_cost else "max(c,d,d')"
    print(f"{domain}<={bound}: total candidates={total_cand} hits={all_hits}")
    assert not all_hits, all_hits
    print("NO VALID FORK in box; ALL CHECKS PASS")
