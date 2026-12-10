"""Exhaust both non-baseline daughters after the analytic case f=3, i>0."""
from sympy import isprime, primerange


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def power_two(n):
    return n > 0 and n & (n - 1) == 0


def first_daughters(i, q=None):
    """Candidates for the daughter with the lesser dyadic cost."""
    r = 0 if q is None else v2(q - 1) - 1
    for v in range(4 - i):
        # s = 1 mod 2f gives k=(s-1)/(2f)<3^v*2^(r-1).
        # Also 2^min(d-1,d-r) divides k+1 whenever the power is positive.
        k_max = (3**v * 2**r - 1) // 2
        if k_max < 1:
            continue
        d_max = max(1, r) + (k_max + 1).bit_length() - 1
        for d in range(1, d_max + 1):
            s = 2**d * 3**v - 1
            if s != 3 and isprime(s):
                yield s, d, v


def check(f, q, i, s, d, v):
    if s % (2 * f) != 1 or q in (3, s) or not isprime(q):
        return []
    h = (q**f + 1) // (q + 1)
    if h % s:
        return []
    t = h // s
    if t % (2 * f) != 1 or t in (3, s, q) or not isprime(t):
        return []
    return [
        (f, q, s, t, i, v, w)
        for w in range(4 - i - v)
        if (t + 1) % 3**w == 0 and power_two((t + 1) // 3**w)
        and v2(t + 1) >= d
    ]


def main():
    hits = set()
    for i in range(4):
        first_exponent = 3 if i == 0 else 5
        q = 2 * 3**i - 1
        if q >= 5 and isprime(q):
            for s, d, v in first_daughters(i, q):
                for f in primerange(first_exponent, (s - 1) // 2 + 1):
                    hits.update(check(f, q, i, s, d, v))
        for s, d, v in first_daughters(i):
            for f in primerange(first_exponent, (s - 1) // 2 + 1):
                if s % (2 * f) != 1:
                    continue
                r = v2(f + s)
                # If c > r then m=r and H_f(q)=s*t < s*27*2^r.
                # Since q>=2^(c-1), H_f(q)>2^((c-1)(f-1)-1).
                c_max = max(r, 1 + ((s * 27).bit_length() + r + 1) // (f - 1))
                for c in range(2, c_max + 1):
                    q = 2**c * 3**i - 1
                    hits.update(check(f, q, i, s, d, v))
    print("Relaxed hits before filtering the anchor partner:", sorted(hits))
    survivors = [row for row in hits if 7 not in row[1:4]]
    print("Hits for the (27,7) anchor:", sorted(survivors))
    assert not survivors
    assert all(5 in row[1:4] or sum(row[-3:]) > 1 for row in hits)
    assert [(3**i - 1)**2 - (3**i - 1) + 1 for i in (1, 2)] == [3, 57]


if __name__ == "__main__":
    main()
