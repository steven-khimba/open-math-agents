"""Exhaust baseline width-nine forks through a supplied prime exponent."""
import argparse

from sympy import isprime, primerange


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def power_two(n):
    return n > 0 and n & (n - 1) == 0


def quotient(q, f):
    return (q**f + 1) // (q + 1)


def permitted(primes, partner):
    return (len(set(primes)) == 3 and not ({3, partner} & set(primes))
            and all(isprime(p) for p in primes))


def baseline(f, budget):
    """Exactly one daughter divides the baseline, using the full 3-adic cost."""
    partner = 5 if budget == 1 else 7
    hits = set()
    for i in range(budget + 1):
        j = int(f == 3 and i > 0)
        if i + j > budget:
            continue
        weight = 3**j
        r = v2(f + weight)
        c_max = max(r, 1 + ((3**budget).bit_length() + r + 1) // (f - 1))
        for c in range(1, c_max + 1):
            scale = 2**c * 3**i
            origin = -scale - 1
            fixed_m = v2(quotient(origin, f) + weight)
            for v in range(budget - i - j + 1):
                max_w = budget - i - j - v
                d = 1
                while True:
                    s = 2**d * 3**v - 1
                    q = scale * s - 1
                    if q < 5:
                        d += 1
                        continue
                    h = quotient(q, f)
                    if c + d > fixed_m and h + weight > 3**(j + max_w) * 2**fixed_m:
                        break
                    d += 1
                    if h % weight or (q + 1) % 3**(i + 1) == 0:
                        continue
                    t = h // weight
                    if t % (2 * f) != 1:
                        continue
                    if not any((t + 1) % 3**w == 0 and power_two((t + 1) // 3**w)
                               for w in range(max_w + 1)):
                        continue
                    if permitted((q, s, t), partner):
                        hits.add((q, f, min(s, t), max(s, t)))
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("maximum", type=int)
    parser.add_argument("--budget", type=int, choices=(1, 3), default=1)
    args = parser.parse_args()
    if args.maximum < 3:
        parser.error("maximum must be at least three")
    hits = set()
    tested = list(primerange(3, args.maximum + 1))
    for f in tested:
        hits |= baseline(f, args.budget)
    print(f"Budget {args.budget}: tested {len(tested)} odd prime exponents "
          f"through {args.maximum}: {sorted(hits)}")


if __name__ == "__main__":
    main()
