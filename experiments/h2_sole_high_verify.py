"""Verify repeated-exponent phase collisions from candidate modular divisors."""

from collections import Counter, defaultdict
from pathlib import Path
from sympy import factorint, isprime
import argparse

BASES = (11, 17, 19, 23, 41, 53, 257)
HERE = Path(__file__).parent
REPORT = HERE / "reports" / "h2_sole_high_roots.txt"


def check(z, t, roots):
    if z not in BASES or not 9 <= t <= 60:
        raise ValueError((z, t))
    demand = Counter()
    for q in sorted(roots):
        if not (3 < q < 2**64 and isprime(q) and pow(z, 1 << t, q) == q - 1):
            raise ValueError((z, t, q))
        # The odd part of z^e+1 is 1 mod 3 for even e.
        # A negative root forces two negative primes with multiplicity.
        if q % 3 == 2:
            return "negative root"
        demand[q] += 1
    pending = sorted(roots)
    while pending:
        p = pending.pop()
        for q, j in factorint(p + 1).items():
            if q == 2 or q == z:
                continue
            if (p + 1) % q ** j or not isprime(q):
                raise ValueError((p, q, j))
            demand[q] += j
            if demand[q] > 1:
                return f"duplicate {q}"
            pending.append(q)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=REPORT)
    args = parser.parse_args()
    pairs = defaultdict(set)
    for line in args.path.read_text().splitlines():
        z, t, q = map(int, line.split())
        pairs[z, t].add(q)
    reasons = Counter()
    for z in BASES:
        out = []
        for (r, t), roots in sorted(pairs.items()):
            if r != z:
                continue
            # Verify every input separately, even if a shorter witness suffices.
            for q in sorted(roots):
                if not 3 < q < 2**64 or not isprime(q) or pow(z, 1 << t, q) != q - 1:
                    raise ValueError((z, t, q))
            reason = check(z, t, roots)
            if not reason:
                raise ValueError((z, t, roots))
            out.append(t)
            reasons[reason] += 1
        print(z, len(out), out)
    if len(pairs) != 127 or sum(reasons.values()) != 127:
        raise ValueError("incomplete coverage")
    print(sum(reasons.values()), "of", len(pairs), reasons)


if __name__ == "__main__":
    main()
