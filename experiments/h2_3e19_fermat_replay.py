"""Verify infinite binary-exponent exclusions for the repeated part 3^19."""
import argparse
from collections import Counter, deque

from h2_fixed_repeated_scan import chase, factors


# (v2(a), Fermat divisor, simple prime receiving at least two copies).
ROWS = (
    (1, 5, 5), (3, 257, 11), (4, 65537, 11), (5, 6700417, 5),
    (6, 274177, 5), (7, 59649589127497217, 31),
    (8, 1238926361552897, 13), (9, 2424833, 5), (10, 45592577, 23),
    (11, 974849, 5), (12, 114689, 5), (13, 2710954639361, 5),
    (15, 1214251009, 5), (16, 825753601, 5), (17, 31065037602817, 23),
    (18, 13631489, 5), (19, 70525124609, 17), (21, 4485296422913, 23),
    (23, 167772161, 13), (25, 25991531462657, 13), (26, 76861124116481, 5),
    (27, 151413703311361, 5), (28, 1766730974551267606529, 5),
    (29, 2405286912458753, 5), (30, 640126220763137, 5),
    (31, 46931635677864055013377, 7), (32, 25409026523137, 5),
    (36, 2748779069441, 23), (37, 701179711390136401921, 5),
    (38, 6597069766657, 5), (39, 46179488366593, 11),
    (40, 326895348124320718380574179329, 31),
    (42, 1529992420282859521, 11), (43, 7482850493766970889994241, 389),
    (48, 2408911986953445595315961857, 5), (52, 74201307460556292097, 31),
    (55, 4179340454199820289, 5), (58, 219055085875300925441, 139),
    (61, 4057181540151185357230047233, 23), (62, 12857380619375557476353, 13),
    (63, 1328165573307087716353, 5), (64, 2634732075339197803231444993, 23),
)


def verify(a, root, collision):
    assert root > 3 and factors(root, 10) == {root: 1}
    assert pow(2, a, root) == root - 1
    demand = Counter({root: 1})
    seen = {3, root}
    pending = deque((3**19 + 1, root + 1))
    while pending:
        for p, k in factors(pending.popleft(), 10).items():
            if p == 2:
                continue
            demand[p] += k
            if p == collision and demand[p] >= 2:
                return
            if p not in seen:
                seen.add(p)
                pending.append(p + 1)
    raise AssertionError((a, root, collision))


FINITE_WITNESSES = (
    (227, 297371, 5), (233, 467, 13), (239, 340337, 131),
    (241, 10411181203, 5), (244, 977, 7),
)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--finite", action="store_true", help="also check a=1..256")
    args = parser.parse_args()
    for t, root, collision in ROWS:
        verify(1 << t, root, collision)
    assert len({t for t, _, _ in ROWS}) == len(ROWS)
    print(f"Verified {len(ROWS)} excluded v2(a) classes for 3^19")
    for row in FINITE_WITNESSES:
        verify(*row)
        print(f"Verified a={row[0]} times odd via seed prime {row[1]} and collision at {row[2]}")
    if args.finite:
        assert chase(3, 2, 1, 15) == ("SOLUTION", "90")
        assert chase(5, 4, 18, 15) == ("SOLUTION", "146361946186458562560000")
        phases = {t for t, _, _ in ROWS}
        explicit = {a for a, _, _ in FINITE_WITNESSES}
        methods = Counter()
        for a in range(1, 257):
            phase = (a & -a).bit_length() - 1
            if phase in phases:
                methods["Fermat phase"] += 1
            elif a in explicit:
                methods["explicit root"] += 1
            else:
                result, witness = chase(3, 19, a, 15)
                assert result == "EXCLUDED", (a, result, witness)
                methods["complete seed chase"] += 1
        print("Verified a=1..256:", dict(methods))
