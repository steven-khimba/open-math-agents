"""Exact disjoint future path bounds and finite continuation of loss-58 records."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from math import gcd, prod
from sympy.ntheory.primetest import mr

W = F(9034497, 8388608)
LOW = W / (1 + F(1, 1 << 1412))


def possible(p):
    # Only use a negative result, a compositeness witness.
    return mr(p, [2, 3, 5, 7, 11, 13, 17])


def starts(odd, after):
    successor = odd << max(1, (after + 1).bit_length() - odd.bit_length())
    while successor < after + 2:
        successor *= 2
    return successor


def bound(after, endpoints, target, depth=8):
    # Discarded primes are composite. Each start covers its whole path,
    # even if it later merges into the path of a different start.
    exponent = (after + 1).bit_length()
    while exponent < 128 and not possible((1 << exponent) - 1):
        exponent += 1
    mersenne = F(4, (1 << exponent) - 2)
    if mersenne >= target:
        return mersenne
    products = [1]
    for p in endpoints:
        products += [p * q for q in products]
    weights = [0]
    for d in products[1:]:
        a = starts(d, after)
        for _ in range(depth):
            if possible(a - 1):
                break
            a *= 2
        weights.append(F(2, a - 2))

    @cache
    def best(mask):
        if not mask:
            return 0
        first = mask & -mask
        rest = mask - first
        subset = rest
        high = 0
        while True:
            high = max(high, weights[first | subset] + best(rest - subset))
            if not subset:
                return high
            subset = (subset - 1) & rest

    total = mersenne + best(len(products) - 1)
    best.cache_clear()
    return total


def explore(ep, a, after, level, stats):
    assert a < W
    if a >= LOW or level > 40:
        raise ValueError(('unresolved', ep, a, after, level))
    gap = 1 - a / LOW
    after = max(after, int(a / (W - a)))
    stats[0] += 1
    stats[1] = max(stats[1], level)
    stats[2] = max(stats[2], after.bit_length())
    if bound(after, ep, gap) < gap:
        return
    # A path starting at p has reciprocal loss <= 2/(p+1).
    # All Mersenne starts together cost <= 4/(p+1).
    last = int((2 * len(ep) + 4) / gap)
    products = [1]
    for p in ep:
        products += [p * q for q in products]
    for mask, d in enumerate(products):
        successor = starts(d, after)
        while successor <= last:
            p = successor - 1
            if possible(p):
                rem = tuple(y for j,y in enumerate(ep) if not mask & (1 << j))
                explore((*rem,p), a * F(successor,p), p, level + 1, stats)
            successor *= 2


def deleted_threshold(B):
    """Truncate at B and delete roots, reserving their distinct inputs."""
    assert 1 << 63 <= B < 1 << 89
    budget = F(1, (1 << 58) + 1) - F(30, B) - F(4, 1 << 89)
    assert budget > 0
    threshold = 0
    for residue in range(105):
        if gcd(residue, 105) != 1:
            continue
        indices = [i for i in range(1, 106) if gcd(16*residue*i+1, 105)==1]
        assert len(indices) >= 12
        weight = 0
        for k, i in enumerate(indices[:12], 1):
            weight += F(1, 16*i)
            threshold = max(threshold, int(weight / (budget + F(2*k, B))) + 1)
    assert 16 * threshold > 1 << 50
    return threshold


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('records', type=Path)
    args = parser.parse_args()
    lines = args.records.read_text().splitlines()
    assert len(lines) == 46
    # A row consuming any input cannot increase the number of open
    # resources. Only the five Mersenne primes above 4095 through
    # this cutoff can add a resource. Charge all later Mersenne
    # starts by a geometric series beginning at exponent 89.
    assert [h for h in range(13, 89) if possible((1 << h) - 1)] == [13,17,19,31,61]
    cutoff = 30 * (1 << 58) + (1 << 35)
    loss = F(30, cutoff) + F(4, 1 << 89)
    assert (1 << 62) < cutoff < (1 << 63)
    assert loss < F(1, (1 << 58) + 1)
    print(f'Thirteenth high vertex at most {cutoff}')
    for t in (64, 66, 70):
        print(f'Thirteen high nonroots through 2^{t} at indices >= {deleted_threshold(1 << t)}')
    stats = [0,0,0]
    retained = 0
    for line in lines:
        slots, _, _, stop, charge, num, den, count, *ep = map(int,line.split())
        assert stop and charge == 0 and count == len(ep) and prod(ep) == den
        assert slots in (0,1)
        a = F(num,den)
        if max(ep) < 1 << 64:
            retained += 1
            gap = 1 - a / LOW
            assert bound(1 << 64, ep, gap) < gap
        explore(tuple(ep), a, 4095, 0, stats)
    print(f'{retained} retained records closed at 2^64')
    print(f'{len(lines)} records, {stats[0]} visits, depth {stats[1]}, '
          f'maximum lower cutoff {stats[2]} bits, no unresolved states.')


if __name__ == '__main__':
    main()
