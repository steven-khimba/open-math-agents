"""Additional odd core multipliers ruled out by inherited factors."""

from functools import cache
from math import gcd, isqrt, prod

from check_q5_s2_core_terminal_roots import verify_forbidden


P31 = (5**124+1)//626
P67 = (5**268+1)//626
P67_FACTOR = 9080418348371887359375390001
P67_FACTOR_SMALL = 386478495679

POCKLINGTON = {
    P31: {2: 4, 3: 2, 5: 4, 7: 1, 11: 1, 13: 1, 31: 1, 41: 1, 61: 1,
          71: 1, 181: 1, 241: 1, 521: 1, 601: 1, 1741: 1, 2281: 1, 7621: 1,
          9161: 1, 390001: 1},
    P67: {2: 4, 3: 2, 5: 4, 7: 1, 13: 1, 23: 1, 31: 1, 67: 1, 89: 1,
          199: 1, 601: 1, 1453: 1, 5281: 1, 390001: 1, 12207031: 1,
          595123: 1, 190771747: 1, 331660297: 1, P67_FACTOR: 1, P67_FACTOR_SMALL: 1},
    P67_FACTOR: {2: 4, 3: 1, 5: 4, 11: 1, 13: 1, 41: 1, 71: 1, 241: 1,
                 521: 1, 9161: 1, 632133361: 1},
    P67_FACTOR_SMALL: {2: 1, 3: 1, 11: 1, 5855734783: 1},
}

# A negative divisor need not be prime. Its prime factors cannot all be 1 mod 3.
NEGATIVE_DIVISORS = {
    23: 150220315444217,
    53: 24452081,
    71: 79054223989942445013826694675156397992474744610986129,
    79: 1195838801,
    101: 579264071033,
    113: 15144597588698899509861911598885490269381956258098349523065767676425622309077158667995506200103502953,
    127: 716754837761,
    157: 89860935737,
    163: 35569303193,
    167: 174991200361488593440562537,
    197: 426352512761489,
    211: 8245419208476283298692528816377521,
    229: 5076473,
}
NEGATIVE_CHILDREN = {67: (P67, 83), 83: (2058554713, 4157),
                     233: (5983441, 101), 271: (5677993, 431)}
SQUARED_CHILDREN = {31: ((P31, 193, 97), 7), 151: ((110455897,), 7)}


@cache
def prime(p):
    if p not in POCKLINGTON:
        assert 2 <= p <= 5855734783
        return all(p % divisor for divisor in range(2, isqrt(p)+1))
    factors = POCKLINGTON[p]
    partial = prod(q**j for q, j in factors.items())
    assert (p-1) % partial == 0 and partial**2 > p and all(prime(q) for q in factors)
    for q in factors:
        assert any(pow(base, p-1, p) == 1 and gcd(pow(base, (p-1)//q, p)-1, p) == 1
                   for base in range(2, 100))
    return True


def verify_new_orders():
    for ell, divisor in NEGATIVE_DIVISORS.items():
        assert divisor % 6 == 5 and pow(5, 4*ell, divisor) == divisor-1
    for ell, (root, child) in NEGATIVE_CHILDREN.items():
        assert prime(root) and pow(5, 4*ell, root) == root-1
        assert child % 6 == 5 and (root+1) % child == 0
    for ell, (path, repeated) in SQUARED_CHILDREN.items():
        assert all(prime(p) and p not in (2, 5) for p in path)
        assert pow(5, 4*ell, path[0]) == path[0]-1
        assert all((p+1) % child == 0 for p, child in zip(path, path[1:]))
        assert prime(repeated) and repeated not in (2, 5) and (path[-1]+1) % repeated**2 == 0
    return set(NEGATIVE_DIVISORS) | set(NEGATIVE_CHILDREN) | set(SQUARED_CHILDREN)


if __name__ == '__main__':
    seen = verify_new_orders()
    assert len(seen) == 19 and not seen & verify_forbidden()
    forbidden = seen | verify_forbidden()
    allowed = [m for m in range(3, 191, 2) if all(m % ell for ell in forbidden)]
    assert allowed == [139]
    print('New forbidden prime factors of m', sorted(seen))
    print('Number of forbidden prime factors', len(forbidden))
    print('Allowed odd m in [3, 191)', allowed)
