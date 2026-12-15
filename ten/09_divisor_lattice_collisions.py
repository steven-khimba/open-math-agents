"""Experiment 9: full cyclotomic lattice overlaps and their log mass."""

from math import log2, sqrt
from sympy import cyclotomic_poly, divisors, factorint


LIMIT = 200_000

SMALLEST = list(range(LIMIT + 1))
for p in range(2, int(LIMIT**0.5) + 1):
    if SMALLEST[p] == p:
        for n in range(p * p, LIMIT + 1, p):
            if SMALLEST[n] == n:
                SMALLEST[n] = p


def distinct_prime_factors(n: int) -> list[int]:
    out = []
    while n > 1:
        p = SMALLEST[n]
        out.append(p)
        while n % p == 0:
            n //= p
    return out


def valuation_seed(a: int, q: int) -> int:
    modulus = q
    value = 0
    while pow(2, a, modulus) == modulus - 1:
        value += 1
        modulus *= q
    return value


def collision_data(a: int) -> list[tuple[int, int]]:
    return [(q, valuation_seed(a, q)) for q in distinct_prime_factors(a)
            if pow(2, a, q) == q - 1]


def cube_cut(a: int) -> int:
    q = int(a ** (1 / 3))
    while (q + 1) ** 3 <= a:
        q += 1
    while q**3 > a:
        q -= 1
    return max(q, 2)


def proved_bound(a: int) -> float:
    """The elementary O(sqrt(a)) collision-log bound in the note."""
    cut = cube_cut(a)
    small = log2(a) * (cut + 1) / 2
    large = 2 * (sqrt(a / 2) + 1)
    return small + large + log2(a)


records = []
for a in range(3, LIMIT + 1):
    collision = collision_data(a)
    bits = sum(v * log2(q) for q, v in collision)
    assert bits <= proved_bound(a) + 1e-10
    if collision:
        records.append((bits / a, a, bits, collision, proved_bound(a)))

records.sort(reverse=True)
print("scan_limit", LIMIT)
print("collision_exponents", len(records))
print("largest_ratios_a_ge_100")
for ratio, a, bits, collision, bound in [row for row in records if row[1] >= 100][:15]:
    print(a, f"ratio={ratio:.8f}", f"bits={bits:.6f}", collision,
          f"proved_bound={bound:.3f}")


def is_prime_power(n: int, q: int) -> bool:
    if n <= 1:
        return False
    while n % q == 0:
        n //= q
    return n == 1


selected = [9, 15, 27, 30, 45, 50, 63, 68, 75, 105, 135, 204]
print("lattice_overlap_controls")
for a in selected:
    s = (a & -a).bit_length() - 1
    m = a >> s
    occurrences: dict[int, list[tuple[int, int]]] = {}
    product = 1
    for d in divisors(m):
        component = int(cyclotomic_poly(2 ** (s + 1) * d, 2))
        product *= component
        for q, e in factorint(component).items():
            occurrences.setdefault(q, []).append((d, e))
    assert product == 2**a + 1
    overlaps = {q: rows for q, rows in occurrences.items() if len(rows) > 1}
    for q, rows in overlaps.items():
        ds = [d for d, _ in rows]
        assert q in distinct_prime_factors(m)
        for i, u in enumerate(ds):
            for v in ds[i + 1:]:
                assert max(u, v) % min(u, v) == 0
                assert is_prime_power(max(u, v) // min(u, v), q)
    print(a, overlaps)
