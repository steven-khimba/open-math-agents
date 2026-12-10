"""Replay the bounded Pell reduction and square-exponent contradictions."""
from sympy import isprime


def main():
    q, p = 1, 1
    pairs = []
    while p <= 10**13:
        assert q*q + 1 == 2*p*p
        if isprime(p) and isprime(q):
            pairs.append((p, q))
        q, p = 3*q + 4*p, 2*q + 3*p
    assert pairs == [(5, 7), (29, 41), (44560482149, 63018038201)]
    baselines = [(p + 1) // ((p + 1) & -(p + 1)) for p, _ in pairs]
    assert baselines == [3, 15, 22280241075]
    assert all(p % 8 == 5 for p, _ in pairs)
    assert all(b % 3 == b % 5 == 0 for b in baselines[1:])

    assert (-5 - 2) % 7 == 0
    assert 239**2 + 1 == 2 * 13**4
    powers = [pow(13, r, 239) for r in range(238)]
    assert len(set(powers)) == 238 and pow(13, 238, 239) == 1
    assert powers.index((-13 - 2) % 239) == 135
    assert (135**2 - 1) % 238 == 136
    print("Saturated indirect odd square case excluded for every even receiving exponent.")


if __name__ == "__main__":
    main()
