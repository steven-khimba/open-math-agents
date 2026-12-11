"""Settle the exponent-seven one-baseline tight fork at width nine.

Open item (`erdos1052-width9-cube-tight-fork-2026-12-10.md`, closing lines,
and `erdos1052-width9-fork-box-270-2026-12-10.md`, last paragraph): the tight
anchor excludes exponent 3 and 5 at every cost and exponent 7 *only* when both
daughters lie outside the baseline.  The one-baseline-daughter case for f=7,
and the larger (27,7) budget, were left open.  This script closes them.

Setup (one baseline daughter).  At an anchor p=3 with delta in {1,3}
(partner 5 resp. 7), write, for an odd prime exponent f=7,

    q^7 + 1 = 2^c 3^u s t,   s + 1 = 2^d 3^v,   t + 1 = 2^D 3^w,
    u + v + w <= delta,      s | q + 1 (baseline daughter),
                             t = H_7(q) = (q^7+1)/(q+1)  (outside baseline),

with s,t,q distinct odd primes, none equal to 3 or the anchor partner.

Lemmas proved and replayed here
-------------------------------
(i)   H_7(q) + 1 = P(q+1), P(A) = A^6 - 7A^5 + 21A^4 - 35A^3 + 35A^2 - 21A + 8.
(ii)  t = H_7(q) is 1 mod 3 always, so w = 0 (since 3 | t+1 would force
      t = -1 mod 3).  Hence t+1 = 2^D and P(A) is a pure power of two.
(iii) t = 2^D - 1 == 7 mod 3^i gives 3^i | 6, so i = v_3(q+1) <= 1.  With
      w = 0 the budget gives u = i and v <= delta - i.
(iv)  t == 7 mod 2^c and t = 2^D - 1 give 2^D == 8 mod 2^c.  For c >= 4 this
      forces D = 3 (else the left side is 0 mod 16), i.e. t = 7, impossible
      since H_7(q) >= H_7(5) = 13021.  Hence c <= 3.
(v)   Put B = A/2^c = 3^i s (odd), F_c(B) = P(2^c B)/2^c.  For c in {1,2},
      F_c(B) is odd for odd B, so c = D and t = 2^c - 1 in {1,3}: excluded.
(vi)  For c = 3, F_3 has odd derivative, hence a unique 2-adic root beta,
      and Taylor expansion gives v_2(F_3(B)) = v_2(B - beta).  The root
      satisfies v_2(beta+1)=1 and v_2(beta+3)=3.  But B = 3^i(2^d 3^v - 1)
      == -3^i mod 2^d, so for d >= 4 we get v_2(B-beta) = v_2(beta+3^i)
      <= 3.  Since t = 2^D - 1 = H_7(q) >= 13021 forces D >= 14, we need
      v_2(F_3(B)) = D - 3 >= 11: contradiction.  Hence d <= 3, and these
      finitely many cases are enumerated below.

Run from the repository root:  python3 -B experiments/w9_tight_seven_baseline.py
"""

from sympy import isprime


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def v3(n):
    value = 0
    while n % 3 == 0:
        n //= 3
        value += 1
    return value


def P(A):
    return (A**6 - 7*A**5 + 21*A**4 - 35*A**3
            + 35*A**2 - 21*A + 8)


def F(c, B):
    assert P((1 << c) * B) % (1 << c) == 0
    return P((1 << c) * B) >> c


def F3(B):
    return F(3, B)


def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0


def main():
    # (i) polynomial identity, checked on every small q including the anchors.
    for q in range(5, 200):
        assert (q**7 + 1) // (q + 1) + 1 == P(q + 1)
    print("(i)   H_7(q)+1 = P(q+1): identity verified for q=5..199")

    # (ii) H_7(q) == 1 (mod 3) for every prime q != 3.
    for q in range(5, 400):
        if isprime(q):
            assert (q**7 + 1) // (q + 1) % 3 == 1
    print("(ii)  H_7(q) == 1 mod 3 for all prime q != 3, hence w = 0")

    # (iii) i <= 1: 2^D - 1 == 1 mod 3 for D odd, so 7 == 1 mod 3^i.
    for D in range(1, 200, 2):
        assert (2**D - 1) % 3 == 1
    assert [i for i in range(1, 6) if 7 % 3**i == 1] == [1]
    print("(iii) i = v_3(q+1) <= 1; u = i, v <= delta - i")

    # (iv) c <= 3.  For c >= 4 the congruence 2^D == 8 (mod 2^c) forces D=3,
    #      whose value t=7 is below the smallest possible H_7(q).
    assert (5**7 + 1) // 6 == 13021 > 7
    for c in range(4, 12):
        assert min(D for D in range(1, 40) if pow(2, D, 1 << c) == 8 % (1 << c)) == 3
    print("(iv)  c <= 3 (c >= 4 would force D = 3 and t = 7 < 13021)")

    # (v) c in {1,2}: F_c(B) is odd for every odd B, so D = c <= 2.
    for c in (1, 2):
        for B in range(1, 200, 2):
            assert F(c, B) & 1, (c, B)
    print("(v)   c=1,2 excluded: F_c(B) odd => D=c => t in {1,3}")

    # (vi) c = 3.  Hensel-lift the unique root beta of F_3 in Z_2.
    K = 200
    beta = 1
    for k in range(1, K):
        if F3(beta) % (1 << (k + 1)):
            beta += 1 << k
    assert F3(beta) % (1 << K) == 0
    dF3 = (15 * (2**15) * beta**5 - 35 * (2**12) * beta**4
           + 84 * (2**9) * beta**3 - 105 * (2**6) * beta**2
           + 70 * (2**3) * beta - 21)
    assert dF3 & 1  # odd derivative => the lift is unique mod every 2^j
    val1, val3 = v2(beta + 1), v2(beta + 3)
    assert (val1, val3) == (1, 3)
    print(f"(vi)  F_3 has unique 2-adic root beta with "
          f"v2(beta+1)={val1}, v2(beta+3)={val3}")

    # Sharp bound: t = H_7(q) >= H_7(5) = 13021 forces D >= 14, so a valid
    # c=3 solution needs v_2(F_3(B)) = D-3 >= 11.  For d >= 4, B = 3^i(2^d 3^v-1)
    # == -3^i mod 2^d and v_2(B-beta) = v_2(beta+3^i) <= 3 < 11: impossible.
    DMAX = 3
    for d in (4, 5, 80):
        for i in (0, 1):
            B = 3**i * ((1 << d) - 1)
            assert v2((B - beta) % (1 << 64)) == v2(beta + 3**i) <= 3
    assert (5**7 + 1) // 6 >= 13021 and 2**13 < 13022 <= 2**14
    print(f"(vi)  d >= 4 impossible (v_2(F_3(B))<=3 < D-3>=11); only d<={DMAX} enumerated")

    # Exhaustive finite enumeration of the surviving c=3 cases at both budgets.
    survivors = []
    tested = 0
    for delta in (1, 3):
        partner = 5 if delta == 1 else 7
        for i in (0, 1):
            for v in range(delta - i + 1):
                for d in range(1, DMAX + 1):
                    s = (1 << d) * 3**v - 1
                    if s <= 3 or not isprime(s):
                        continue
                    B = 3**i * s
                    A = 8 * B
                    tested += 1
                    if not is_power_of_two(P(A)):
                        continue
                    t = P(A) - 1
                    q = A - 1
                    if not (isprime(q) and isprime(t)):
                        continue
                    if len({q, s, t}) != 3 or 3 in (q, s, t) or q == partner:
                        continue
                    if v3(q + 1) != i or v2(s + 1) != d or v3(s + 1) != v:
                        continue
                    survivors.append((delta, i, v, d, s, q, t, P(A).bit_length() - 1))
    assert survivors == [], survivors
    print(f"(vi)  enumerated {tested} (delta,i,v,d) cases with c=3, d<={DMAX}: "
          f"no valid fork")

    # Independent cross-check of the raw fork equations at small costs: no
    # exponent-7 one-baseline configuration anywhere in the small box.
    raw = 0
    for delta in (1, 3):
        partner = 5 if delta == 1 else 7
        for c in range(1, 12):
            for i in (0, 1):
                if i > delta:
                    continue
                for v in range(delta - i + 1):
                    for d in range(1, 12):
                        s = (1 << d) * 3**v - 1
                        if s <= 3 or not isprime(s):
                            continue
                        q = (1 << c) * 3**i * s - 1
                        if q < 5 or not isprime(q) or q in (3, partner, s):
                            continue
                        raw += 1
                        t = (q**7 + 1) // (q + 1)
                        if is_power_of_two(t + 1) and isprime(t) and t not in (3, s, q):
                            raise AssertionError(("raw hit", delta, c, i, v, d, s, q, t))
    print(f"cross-check: raw box searched {raw} primes q; no one-baseline f=7 fork")

    print("CONCLUSION: the exponent-7 one-baseline tight fork is impossible at "
          "both anchors (9,5) and (27,7), for every dyadic cost.")


if __name__ == "__main__":
    main()
