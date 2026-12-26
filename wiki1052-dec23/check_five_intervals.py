"""Necessary intervals for every j. No floating point comparisons."""

from check_five_residual import F, clusters, prod


def merged(mode):
    rows = clusters(mode)
    fixed = 13 if mode == 1 else 313 if mode == 2 else None
    intervals = []
    for mask in range(1 << len(rows)):
        if fixed and not any(
            mask >> i & 1 and fixed in row for i, row in enumerate(rows)
        ):
            continue
        lo = prod(
            (F(x + 1, x) for i, row in enumerate(rows) if mask >> i & 1 for x in row),
            start=F(1),
        )
        hi = F(3, 2) / prod(
            F(x + 1, x) for i, row in enumerate(rows) if not mask >> i & 1 for x in row
        )
        assert 1 <= lo < hi <= F(3, 2)
        intervals.append((lo, hi))
    union = []
    for lo, hi in sorted(intervals):
        if union and union[-1][1] >= lo:
            union[-1] = (union[-1][0], max(hi, union[-1][1]))
        else:
            union.append((lo, hi))
    return union


for mode, limit in ((1, 244), (2, 418), (3, 571)):
    u = merged(mode)
    print("class", mode, "intervals", len(u))
    for l, h in u:
        print(str(l), str(h))
    weight = prod(h / l for l, h in u)
    assert weight**1000 < 2**limit
    print("upper density <", limit, "/1000")
    j = (0, 27, 21, 20)[mode]
    assert any(lo < F(1 << (5**j).bit_length(), 5**j) < hi for lo, hi in u)
