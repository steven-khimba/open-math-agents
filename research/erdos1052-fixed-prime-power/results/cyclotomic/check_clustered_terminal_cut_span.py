"""Replay the normalized terminal samples and their Vandermonde gap."""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod


def divided_difference(values, nodes):
    return sum(
        Fraction(value, prod(node - other for other in nodes if other != node))
        for value, node in zip(values, nodes)
    )


def verify(terminals, c, b):
    ell, q0 = terminals[-1]
    moduli = [q * 2**k - 1 for k, q in terminals]
    assert all(gcd(p, r) == 1 for p, r in combinations(moduli, 2))
    modulus = prod(moduli)
    d = -c * pow(2, b, modulus) % modulus or modulus
    s = (-b) % ell
    u = (b + s) // ell
    m, rem = divmod(2**s * q0**u * d + c, moduli[-1])
    assert not rem
    earlier = terminals[:-1]
    n = len(earlier)
    a = prod(q**(u - 1) for _, q in earlier)
    x = 2**ell * lcm(*(q for _, q in earlier))
    nodes, values, small_terms = [], [], []
    for (k, q), modulus in zip(earlier, moduli):
        scale = q * 2**k
        z = x // scale
        e = a * c * sum(Fraction(q0 * 2**ell, scale)**j for j in range(u))
        assert e.denominator == 1
        factor, rem = divmod(a * m + e.numerator, modulus)
        assert not rem
        nodes.append(z)
        values.append(scale * factor)
        small_terms.append(Fraction(e * x, x - z))
    diff = divided_difference(values, nodes)
    small_diff = divided_difference(small_terms, nodes)
    vandermonde = prod(abs(i-j) for i, j in combinations(nodes, 2))
    grid = diff * vandermonde / 2**min(k for k, _ in terminals)
    assert grid.denominator == 1 and grid >= 1
    assert small_diff >= 0
    assert diff - small_diff == Fraction(a * m * x, prod(x-z for z in nodes))


def main():
    # Pairwise coprime Mersenne moduli are sufficient for this algebraic replay.
    groups = [
        [(1009, 1), (1013, 1), (1019, 1), (1021, 1)],
        [(997, 1), (1009, 1), (1013, 1)],
        [(5, 3), (6, 3), (8, 3), (10, 3)],
    ]
    cases = 0
    for group in groups:
        for width in range(2, len(group) + 1):
            for terminals in combinations(group, width):
                moduli = [q * 2**k - 1 for k, q in terminals]
                if any(gcd(p, r) != 1 for p, r in combinations(moduli, 2)):
                    continue
                ell = terminals[-1][0]
                for c in (1, 3, 17):
                    for b in range(ell - 2, width * ell + 1, max(1, ell // 7)):
                        verify(terminals, c, b)
                        cases += 1
    print(f"{cases} exact clustered-terminal Vandermonde checks")
    grids = 0
    for n in range(2, 10):
        for spacing in range(1, 8):
            ell = 101 + n * spacing
            nodes = [2**((n-i) * spacing) for i in range(n)]
            odd_grid = prod(2**(j*spacing)-1 for j in range(1, n))
            minimum = ell - spacing * n*(n+1)//2
            for i, node in enumerate(nodes):
                denominator = abs(prod(node-other for other in nodes if other != node))
                low_bit = denominator & -denominator
                assert odd_grid % (denominator // low_bit) == 0
                assert ell - (n-i)*spacing - (low_bit.bit_length()-1) >= minimum
                grids += 1
    print(f"{grids} arithmetic-progression grid checks")


if __name__ == "__main__":
    main()
