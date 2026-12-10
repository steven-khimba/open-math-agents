"""Certify new phase-two divisor collisions at forced terminal 17 for 3^19."""

from functools import cache
from math import gcd, prod

from sympy import factorint


# Odd prime divisor d of u -> a forced prime path ending at 17, where
# a=4u.  The first entry divides 2^(4d)+1; every later entry divides its
# predecessor plus one.
PATHS = {
    227: (83537, 17),
    229: (24060283912401409, 2406028391240141, 401004731873357, 937, 67, 17),
    233: (74561, 17),
    257: (2685107860437307121, 302749106327, 1749833, 97213, 3739, 17),
    263: (22625271329336833, 17),
    269: (4037153, 61169, 2039, 17),
    271: (
        1615504491521016767576038002257684567731553108092683255522094320022452740081,
        67,
        17,
    ),
    277: (476041121, 26446729, 17),
    283: (362073730366785443780868881, 16421, 17),
    311: (8778793553, 6917, 1153, 577, 17),
    313: (57363423644587057, 28681711822293529, 2865305876353, 100999, 101, 17),
    331: (21389674513313, 17),
    337: (5114319759089, 17),
    347: (16657, 8329, 17),
    349: (6345222049, 1738417, 2549, 17),
    367: (281857, 140929, 17),
    373: (102516249275294547005951333267300657, 17),
    379: (2650815181437591114209, 17),
    383: (20072215327552084481, 229703, 17),
    397: (2364210050232081194665562921677846289, 82454715848839517922212872663, 17),
}


@cache
def lucas_prime(n):
    """Prove primality recursively from a complete factorisation of n-1."""
    if n == 2:
        return True
    if n < 2 or n % 2 == 0:
        return False
    factors = {int(p): e for p, e in factorint(n - 1).items()}
    if prod(p**e for p, e in factors.items()) != n - 1:
        return False
    if not all(lucas_prime(p) for p in factors):
        return False
    for witness in range(2, 1000):
        if pow(witness, n - 1, n) != 1:
            continue
        if all(
            gcd(pow(witness, (n - 1) // p, n) - 1, n) == 1
            for p in factors
        ):
            return True
    return False


def verify():
    assert 2**4 + 1 == 17

    # The 3^19 closure has dyadic cost 23 and returns five copies of 3.
    successors = {
        3: (2, {2851: 1, 101917: 1}),
        5: (1, {3: 1}),
        7: (3, {}),
        11: (2, {3: 1}),
        13: (1, {7: 1}),
        23: (3, {3: 1}),
        31: (5, {}),
        131: (2, {3: 1, 11: 1}),
        389: (1, {3: 1, 5: 1, 13: 1}),
        2851: (2, {23: 1, 31: 1}),
        101917: (1, {131: 1, 389: 1}),
    }
    for source, (cost, factors) in successors.items():
        value = 3**19 if source == 3 else source
        assert value + 1 == 2**cost * prod(p**e for p, e in factors.items())
    fixed_cost = sum(cost for cost, _ in successors.values())
    fixed_return = sum(factors.get(3, 0) for _, factors in successors.values())
    assert (fixed_cost, fixed_return) == (23, 5)
    assert 17 + 1 == 2 * 3**2
    fixed_cost_with_17 = fixed_cost + 1
    remaining_three_capacity = 19 - fixed_return - 2
    assert (fixed_cost_with_17, remaining_three_capacity) == (24, 12)

    for divisor, path in PATHS.items():
        root, *tail = path
        assert lucas_prime(divisor)
        assert all(lucas_prime(p) for p in path)
        assert pow(2, 4 * divisor, root) == root - 1
        for source, target in zip(path, path[1:]):
            assert (source + 1) % target == 0
        assert tail and tail[-1] == 17

    print(f"Certified {len(PATHS)} new phase-two divisor progressions.")
    print(f"Excluded odd prime divisors: {tuple(PATHS)}.")
    print("Fixed t=2 closure: dyadic cost 24; twelve copies of 3 remain.")
    print("Every recorded auxiliary path gives a second demand at binary-saturated 17.")


if __name__ == "__main__":
    verify()
