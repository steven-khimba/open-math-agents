"""One-node rational certificates for the four forced supports of core 3^11."""
from fractions import Fraction
from math import ceil

CORE_ABUNDANCE = Fraction(8192, 6561)
FORBIDDEN = {3, 7, 17, 67, 83, 331, 661}
CAPACITY = 8
THRESHOLD = 2 - Fraction(1, 2**8)
SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)

def survives_small(n):
    return all(n == p or n % p for p in SMALL)

def simple_bound(p):
    return Fraction(p + 1, p - 1)

def chain_bound(p):
    first = 2*p - 1
    while not survives_small(first):
        first += 2*p
    return Fraction(p + 1, p) * simple_bound(first)

def upper_bound(extra_forbidden):
    forbidden = FORBIDDEN | extra_forbidden
    # Finitely many small Mersennes: 31 and 127.
    # All later possible prime exponents are >=11, log tail <=2^-8.
    mersenne = Fraction(64, 63) * Fraction(256, 255)
    if 31 not in forbidden:
        mersenne *= Fraction(16, 15)

    # A terminal with b>=8 has p >= 2^8*3 - 1. Permit up to b slots
    # of fictitious such terminals, each costing a single unit.
    high = simple_bound(2**8 * 3 - 1)
    pure_bound = [high**budget for budget in range(CAPACITY + 1)]
    for j in range(1, CAPACITY + 1):
        for b in range(1, 8):
            n = 2**b * 3**j - 1
            if n in forbidden or not survives_small(n):
                continue
            bound = chain_bound(n)
            for budget in range(CAPACITY, j - 1, -1):
                pure_bound[budget] = max(pure_bound[budget], bound * pure_bound[budget-j])
    return CORE_ABUNDANCE * mersenne * pure_bound[CAPACITY]

def main():
    for forbidden in ({5}, {11, 23}, {11, 31}, {11, 47, 53}):
        bound = upper_bound(forbidden)
        assert bound < THRESHOLD
        rounded_up = ceil(bound * 10**8)
        assert Fraction(rounded_up, 10**8) < THRESHOLD
        print(f"Exclude {sorted(forbidden)}. Abundance ≤ {rounded_up}/100000000 < {THRESHOLD}.")

if __name__ == "__main__":
    main()
