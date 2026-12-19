"""Search exact one-square APs across endpoint cube-core pairs.

Every canonical powerful integer is ``a^2 b^3`` with squarefree ``b``.
For each middle square x^2, only the nearest coefficient on either side can
lie inside the neighbouring-square window |q-x^2|<2x.  This makes the search
linear in x times the number of cores.
"""

from argparse import ArgumentParser
from math import gcd, isqrt


def squarefree(n: int) -> bool:
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


def iroot(n: int, k: int) -> int:
    lo, hi = 0, 1
    while hi**k <= n:
        hi *= 2
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**k <= n:
            lo = m
        else:
            hi = m
    return lo


def powerful_interior(left: int, right: int) -> set[int]:
    """Exhaustively enumerate a^2 b^3 in (left,right)."""
    bound = iroot(right - 1, 5)
    found: set[int] = set()
    for b in range(1, bound + 1):
        cube = b**3
        for a in range(isqrt(left // cube) + 1,
                       isqrt((right - 1) // cube) + 1):
            found.add(a * a * cube)
    for a in range(1, bound + 1):
        square = a * a
        lower = max(bound + 1, iroot(left // square, 3) + 1)
        for b in range(lower, iroot((right - 1) // square, 3) + 1):
            found.add(square * b**3)
    return found


def search(limit_x: int, core_limit: int):
    cores = [b for b in range(1, core_limit + 1) if squarefree(b)]
    best: dict[tuple[int, int], tuple[int, int, int, int, int]] = {}
    candidates = []
    for x in range(2, limit_x + 1):
        middle = x * x
        below: dict[int, tuple[int, int]] = {}
        above: dict[int, tuple[int, int]] = {}
        for b in cores:
            cube = b**3
            a = isqrt(middle // cube)
            for coefficient in (a, a + 1):
                if coefficient == 0:
                    continue
                q = coefficient * coefficient * cube
                delta = q - middle
                if not delta or abs(delta) >= 2 * x:
                    continue
                target = below if delta < 0 else above
                target.setdefault(abs(delta), (b, coefficient))
        for gap in below.keys() & above.keys():
            lb, la = below[gap]
            rb, ra = above[gap]
            if lb == rb:
                continue
            left, right = middle - gap, middle + gap
            key = tuple(sorted((lb, rb)))
            row = (gap, x, lb, la, rb, ra)
            previous = best.get(key)
            if previous is None or gap * previous[1] < previous[0] * x:
                best[key] = row
            interior = powerful_interior(left, right)
            if interior == {middle}:
                candidates.append(row)
    return cores, best, candidates


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--limit-x", type=int, default=2_000_000)
    parser.add_argument("--core-limit", type=int, default=50)
    args = parser.parse_args()
    cores, best, candidates = search(args.limit_x, args.core_limit)
    print(f"limit_x={args.limit_x} cores={len(cores)} pairs={len(best)}")
    print("ten smallest gap/x rows")
    for row in sorted(best.values(), key=lambda r: r[0] / r[1])[:10]:
        gap, x, lb, la, rb, ra = row
        print(f"x={x} gap={gap} ratio={gap/x:.12g} left={lb}^3*{la}^2 right={rb}^3*{ra}^2")
    print(f"certified_consecutive={len(candidates)}")
    for gap, x, lb, la, rb, ra in candidates:
        print(f"CERT x={x} gap={gap} left={lb}^3*{la}^2 right={rb}^3*{ra}^2")


if __name__ == "__main__":
    main()
