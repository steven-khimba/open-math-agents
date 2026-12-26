"""Finite controls for ApproxRadical.md, no claim of an asymptotic check."""
from itertools import permutations
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def v2(x):
    assert x > 0
    return (x & -x).bit_length() - 1


def local():
    first = [(p, e) for p in (3, 7, 11, 31, 127, 8191) for e in (3, 5, 7)]
    rest = [3, 5, 7, 11, 13, 17, 19, 23, 31, 127, 257, 8191]
    count = exact = 0
    for p, e in first:
        for x, y in permutations([q for q in rest if q != p], 2):
            for f in (1, 2, 3):
                X, Y, Z = p**e, x**f, y
                t, U, tj = [v2(v+1) for v in (X, Y, Z)]
                b = (p+1) >> t
                assert X+1 >> t & ((1 << t)-1) == e*b % (1 << t)
                P, Q = gcd(X+1, Y), gcd(Y+1, Z)
                alpha = [(X+1)//P >> t, (Y+1)//Q >> U]
                beta = [Y//P, Z//Q]
                D = prod(beta)
                M = prod(alpha)
                V = alpha[0]*beta[1]
                assert D*((X+1) >> t) == (M*Z << U)-V
                if t > U:
                    R = D*e*b + V
                    assert R % (1 << U) == 0
                    R >>= U
                    assert (R+M) % (1 << min(t-U, tj)) == 0
                    count += 1
                    exact += v2(R+M) == min(t-U, tj)
    print("two-cost congruences", count, "exact valuations", exact)


def levels():
    rng = Random(1052)
    trials = 0
    for d in range(2, 16):
        for sigma in (0, 1):
            T = [1 << (l*(l+1)//2+sigma*l) for l in range(d+1)]
            for _ in range(100):
                costs = [rng.randint(1,rng.choice(T)) for _ in range(80)]
                # Assign a nonnegative weight sufficient for every pair.
                w = [0]*len(costs)
                for i, t in enumerate(costs):
                    U = 0
                    for j in range(i+1, len(costs)):
                        w[i] = max(w[i], min(t-U, costs[j]))
                        U += costs[j]
                W = sum(w)
                bound = 0
                for l in range(d):
                    bound = 2*bound + (1 << (l+4))*W
                    if l < d-1:
                        bound += T[l+1]
                        assert sum(t for t in costs if t < T[l+1]) <= bound
                assert sum(costs)-max(costs) <= bound
                assert bound <= d*(1 << (d+3))*W + 4*T[d-1]
                trials += 1
    print("threshold recurrences", trials)


if __name__ == "__main__":
    local()
    levels()
