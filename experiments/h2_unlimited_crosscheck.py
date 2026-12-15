"""Alternative enumeration for the unlimited-return screen, using dyadic blocks."""

from fractions import Fraction
from itertools import combinations
from math import prod
from sympy import primerange, isprime


def verify(z, mode):
    high = Fraction(5, 4) if mode == "five" else Fraction(3, 2)
    scale = 2**28 if mode == "five" else 2**6
    low = high * Fraction(scale, scale + 1)
    w = z ** (4 if z == 97 else 3)
    low *= Fraction(w, w + 1)
    if mode == "other":
        low *= Fraction(17, 18)
    visits = 0
    peak = 0

    def dfs(ends, last, num):
        nonlocal visits, peak
        visits += 1
        den = prod(ends)
        if num * low.denominator >= den * low.numerator:
            raise ValueError((z, mode, ends, num, den))
        # Future starts have successors at least S. Every current
        # endpoint pays 2/S. Count all terminal successors explicitly
        # by summing geometric series for each power of z.
        S = 1 << ((last + 1).bit_length() - 1)
        while True:
            tail = Fraction(2 * len(ends), S)
            power = 1
            while 2 * power < S:
                x = 2 * power
                while x < S:
                    x *= 2
                tail += Fraction(4, x)
                power *= z
            tail += Fraction(2 * z, power * (z - 1))
            if num * low.denominator * tail.denominator < den * low.numerator * (
                tail.denominator - tail.numerator
            ):
                return
            peak = max(peak, 2 * S)
            for size in range(len(ends) + 1):
                for sub in combinations(ends, size):
                    d = prod(sub)
                    power = d
                    while power < S:
                        x = power << 1
                        while x < S:
                            x *= 2
                        p = x - 1
                        if (
                            p > last
                            and p != z
                            and p % 3 == 1
                            and num * x * high.denominator < den * p * high.numerator
                        ):
                            if p >= 2**64:
                                raise ValueError("primality range")
                            if isprime(p):
                                dfs(
                                    tuple(q for q in ends if q not in sub) + (p,),
                                    p,
                                    num * (x // d),
                                )
                        power *= z
            S *= 2

    dfs((), 5, 1)
    return visits, peak


if __name__ == "__main__":
    from sympy import factorint

    if factorint(2**32 + 1) != {641: 1, 6700417: 1}:
        raise ValueError("Fermat 5")
    pending = [6700417]
    sources = set()
    seen = set()
    while pending:
        p = pending.pop()
        if p in seen:
            continue
        seen.add(p)
        children = set(factorint(p + 1)) - {2, 641}
        if 3 in children:
            sources.add(p)
        pending.extend(children)
    if not {5, 335021} <= sources:
        raise ValueError(sources)
    exceptions = {3, 5, 11, 17, 19, 23, 41, 53, 257}
    for mode in ("five", "other"):
        results = [
            verify(z, mode)
            for z in primerange(7, 1269)
            if mode != "five" or z not in exceptions - {257}
        ]
        print(
            mode,
            len(results),
            "bases",
            sum(v for v, _ in results),
            "visits",
            max(h for _, h in results),
            "maximum block end",
        )
