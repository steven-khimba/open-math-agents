"""Exact finite-bit exclusions for Fermat root stars with arbitrary degree."""

from functools import cache
from itertools import combinations

PROFILES = {
    11: (8, frozenset((7, 17, 67, 83, 331, 661))),
    13: (9, frozenset((5, 7, 13, 17, 19, 103, 617, 398581))),
    19: (14, frozenset((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917))),
}
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


@cache
def possible_prime(p):
    """False has a compositeness witness; True may overcount primes."""
    if p < 2:
        return False
    for base in BASES:
        if p % base == 0:
            return p == base
    odd = p - 1
    valuation = 0
    while odd % 2 == 0:
        odd //= 2
        valuation += 1
    for base in BASES:
        residue = pow(base, odd, p)
        if residue in (1, p-1):
            continue
        for _ in range(valuation-1):
            residue = residue*residue % p
            if residue == p-1:
                break
        else:
            return False
    return True


def test(budget, core, precision):
    modulus = 2**precision

    @cache
    def selections(k, available):
        allowed = [
            j for j in range(available+1)
            if (p := 2**k * 3**j - 1) > 3 and p not in core
            and (j > 0 or possible_prime(k)) and possible_prime(p)
        ]
        options = []
        for width in range(len(allowed)+1):
            for chosen in combinations(allowed, width):
                charge = sum(chosen)
                if charge <= available:
                    residue = 1
                    for j in chosen:
                        residue = residue*(1-2**k * 3**j) % modulus
                    options.append((charge, residue, bool(chosen)))
        return options

    def scan(root_charge, sign):
        target = pow(sign*3**root_charge, -1, modulus)
        available = budget - root_charge
        states = {(0, 1, False)}
        for k in range(1, precision):
            options = selections(k, available)
            prefix_modulus = 2**(k+1)
            states = {
                (spent+charge, residue*factor % modulus, chosen or nonempty)
                for spent, residue, chosen in states
                for charge, factor, nonempty in options
                if spent+charge <= available and (residue*factor-target) % prefix_modulus == 0
            }
            if not states:
                break
        return k, states

    failed_at = []
    for root_charge in range(1, budget+1):
        for sign in (-1, 1):
            position, states = scan(root_charge, sign)
            assert not states
            failed_at.append(position)
    assert not scan(0, -1)[1]
    assert scan(0, 1)[1] == {(0, 1, False)}
    return max(failed_at)


if __name__ == "__main__":
    for exponent, (budget, core) in PROFILES.items():
        precision = 80
        charged_limit = test(budget, core, precision)
        assert charged_limit == {11: 22, 13: 22, 19: 26}[exponent]
        assert all(bin(3**j).count("1") <= 2*j for j in range(1, budget+1))
        print("core", exponent, "charged stars eliminated at height", charged_limit,
              "neutral stars: even degree, all child exponents at least", precision)
