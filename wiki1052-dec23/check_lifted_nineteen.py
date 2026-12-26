"""Exact arithmetic controls for LiftedNineteen.md."""
from fractions import Fraction

from sympy import sqrt_mod


D7 = Fraction(3**7, 2**11)


def pow2(k):
    return Fraction(2**k) if k >= 0 else Fraction(1, 2**(-k))


def limiting_windows(j):
    out = []
    for k in range(-2, 20):
        lo = Fraction(3**j, 1) / (D7 * pow2(k))
        hi = Fraction(3**j, 1) / pow2(k)
        lo = max(lo, Fraction(1))
        hi = min(hi, Fraction(2))
        if lo <= hi:
            out.append((lo, hi))
    return out


EXPECTED = {
    0: [(Fraction(4096, 2187), Fraction(2)),
        (Fraction(1), Fraction(1))],
    1: [(Fraction(1024, 729), Fraction(3, 2))],
    2: [(Fraction(256, 243), Fraction(9, 8))],
    3: [(Fraction(128, 81), Fraction(27, 16))],
    4: [(Fraction(32, 27), Fraction(81, 64))],
    5: [(Fraction(16, 9), Fraction(243, 128))],
    6: [(Fraction(4, 3), Fraction(729, 512))],
    7: [(Fraction(2), Fraction(2)),
        (Fraction(1), Fraction(2187, 2048))],
}


for j in range(8):
    assert limiting_windows(j) == EXPECTED[j]

closed_tree = (2851, 101917, 23, 31, 131, 389, 11, 5, 13, 7)
roots = {ell: tuple(sqrt_mod(-1, ell, all_roots=True))
         for ell in closed_tree}
assert roots[5] == (2, 3)
assert roots[13] == (5, 8)
assert roots[389] == (115, 274)
assert roots[101917] == (12323, 89594)
assert all(not roots[ell] for ell in (2851, 23, 31, 131, 11, 7))

safe_p_roots = {
    ell: tuple(((r - 1) * pow(2, -1, ell)) % ell for r in rs)
    for ell, rs in roots.items() if rs
}
assert safe_p_roots[5] == (3, 1)
assert set(safe_p_roots[13]) == {2, 10}
assert set(safe_p_roots[389]) == {57, 331}
assert set(safe_p_roots[101917]) == {6161, 95755}

print("Eight mantissa windows and the closed-tree residues verified")
