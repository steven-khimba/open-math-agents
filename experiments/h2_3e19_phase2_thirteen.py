"""Generate the root-tree checks needed at cap thirteen."""
from fractions import Fraction
from itertools import combinations
from math import prod
from sympy import primerange, isprime
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states

def check_bounds(states):
    assert max((a.numerator & -a.numerator).bit_length() - 1
               for _, _, a in states) == 54
    scale = max(17 * a.denominator * 3**c for _, c, a in states)
    paid = sum((26, 38, 52, 62, 64, 64, 64, 80, 80))
    for j in range(9, 13):
        paid = 2 * paid + (scale * 3**(13 + j)).bit_length() - j
    assert (23 + 54 + 13 + paid) // 4 == 2531
    # Retain exactly eleven nonroots, and bound the two missing costs.
    L = 309
    first = L + (17 * 3**25).bit_length()
    second = L + first + (17 * 3**26).bit_length() - 1
    assert 23 + L + 13 + first + second == 1405 < 4 * MIN_INDEX
    # A weight-one remaining component is a small endpoint, unused 3
    # or a Mersenne prime. Mersenne primes cannot be repeated.
    exponents = [h for h in range(64, 12, -1) if isprime(2**h - 1)]
    assert exponents == [61, 31, 19, 17, 13]
    one = [1 << h for h in exponents] + [4096] * 5
    maximum = max((1 << (64 * k)) * prod(one[:5 - 2*k]) for k in range(3))
    assert maximum == 1 << 189
    # D' excludes unused copies of 3, at most five of which can remain.
    assert (1 << (128 + 189)) * PHASE_TWO_ABUNDANCE < (1 << 310) * 3**7


def generate():
    upper = PHASE_TWO_ABUNDANCE
    states = list(prefix_states(CUTOFF, 12, upper / (1 + Fraction(1, 1 << 1412)),
                                upper, terminal_is_seed=True))
    assert len(states) == 11632
    check_bounds(states)
    pools = {tuple(sorted((*ep, *((3,) * c)))) for ep, c, _ in states}
    assert max(map(len, pools)) == 10
    indices = list(primerange(MIN_INDEX, 2532))
    print(len(indices), *indices)
    for size in range(1, 8):
        groups = {g for pool in pools for k in range(7 + int(len(pool) >= 9) - size)
                  for g in combinations(pool, k)}
        print(size, len(groups))
        for g in sorted(groups):
            print(len(g), *g)

if __name__ == '__main__':
    generate()
