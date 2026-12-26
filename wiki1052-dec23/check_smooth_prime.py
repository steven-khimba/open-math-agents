"""Fermat prime obstruction. Uses the independent five-path ledger of SixSmooth."""

from sympy import factorint, isprime
from check_six_smooth import run


def check():
    mersenne = tuple(2**j - 1 for j in range(3, 53) if isprime(2**j - 1))
    assert mersenne == (7, 31, 127, 8191, 131071, 524287, 2147483647)
    candidates = []
    for p in (17, 257, 65537):
        e = 2
        while p**e < 2**52:
            support = tuple(sorted(factorint((p**e + 1) // 2)))
            if len(support) <= 2:
                candidates.append((p, e, support))
            e += 2
    assert candidates == [
        (17, 2, (5, 29)),
        (17, 4, (41761,)),
        (17, 8, (18913, 184417)),
        (257, 2, (5, 1321)),
        (257, 4, (17, 128307953)),
    ]
    q = 41761
    assert isprime(q) and (q + 1) // 2 == 7 * 19 * 157
    assert (q * q + 1) // 2 == 13 * 293 * 228929
    assert all(isprime(p) for p in (7, 19, 157, 13, 293, 228929))
    assert q**4 > 2**52 and q % 11 == 5 and pow(q, 5, 11) == 1 and (q - 1) % 64 == 32
    for j, k, r in [
        (1, 1, 13),
        (2, 1, 17),
        (3, 2, 37),
        (4, 1, 97),
        (5, 3, 113),
        (6, 2, 61),
    ]:
        x = q ** (2**j)
        assert (x - 1) % 2 ** (k + 1) == 0
        z = 1 + (x - 1) // 2**k
        assert isprime(r) and z > r and z % r == 0 and z % (r * r) != 0
        if j >= 2:
            assert z > 2**52
        print("reverse obstruction", j, k, r)
    for p, e, support in candidates:
        if len(support) == 2:
            counts = [run((p,) + support + (r,))[0] for r in mersenne]
            print("head", p, e, support, "prefixes", sum(counts), flush=True)
    print("internal 17^4", run((17, 7, 19, 157))[0])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
