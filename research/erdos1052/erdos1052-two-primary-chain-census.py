"""Exact abundance gap and census for at most two full odd-primary chains."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod

@lru_cache(maxsize=16384)
def primary(row):
    """Identify an odd prime power by its smallest prime factor."""
    for prime in range(3, isqrt(row)+1, 2):
        if row % prime:
            continue
        quotient = row
        exponent = 0
        while quotient % prime == 0:
            quotient //= prime
            exponent += 1
        return (prime, exponent) if quotient == 1 else None
    return row, 1

def next_possible(path, minimum):
    if not path:
        return minimum
    return 2*((minimum+2*path[-1])//(2*path[-1]))*path[-1]-1

def allowed(row, known):
    """Check distinct bases and the odd valuation budget in a prefix."""
    data = primary(row)
    if data is None:
        return False
    prime, _ = data
    for other in known:
        other_prime, _ = primary(other)
        if other_prime == prime:
            return False
    for value in known+(row,):
        prime, remaining = primary(value)
        for donor in known+(row,):
            supply = donor+1
            while supply % prime == 0:
                supply //= prime
                remaining -= 1
                if remaining < 0:
                    return False
    return True

def candidates(left, right, minimum, maximum):
    if not left:
        yield from ((x, True) for x in range(minimum, maximum+1, 2))
        return
    yield from ((x, True) for x in range(next_possible(left, minimum), maximum+1, 2*left[-1]))
    right_step = 2*right[-1] if right else 2
    yield from ((x, False) for x in range(next_possible(right, minimum), maximum+1, right_step))


def search(target, *, strictly_below=False):
    stack = [((), (), Fraction(1))]
    counts = []
    matches = set()
    excluded = Fraction(1)
    while stack:
        left, right, abundance = stack.pop()
        depth = len(left)+len(right)
        if depth == len(counts):
            counts.append(0)
        counts[depth] += 1
        if abundance == target:
            matches.add(tuple(sorted(left+right)))
            continue
        if not strictly_below:
            # Every reduced denominator prime must divide an unseen primary.
            residual = target / abundance
            if residual.denominator % 2 == 0:
                continue
            if gcd(residual.denominator, prod(left+right)) != 1:
                continue
        last = max(left[-1] if left else 1, right[-1] if right else 1)

        def upper(minimum):
            x = next_possible(left, minimum)
            y = next_possible(right, minimum)
            return abundance * Fraction(x+1,x-1) * Fraction(y+1,y-1)

        # Find the first odd lower bound whose two tails cannot reach target.
        lo, hi = 0, 1
        while upper(last+2*hi) >= target:
            lo, hi = hi, 2*hi
        while hi-lo>1:
            middle = (lo+hi)//2
            if upper(last+2*middle) >= target:
                lo = middle
            else:
                hi = middle
        excluded = max(excluded, abundance, upper(last+2*hi))
        for row, is_left in candidates(left, right, last+2, last+2*lo):
            value = abundance * Fraction(row+1,row)
            if value > target or (strictly_below and value == target):
                continue
            if allowed(row, left+right):
                state = (left+(row,),right,value) if is_left else (left,right+(row,),value)
                stack.append(state)
    return counts, excluded, matches


if __name__ == '__main__':
    counts, cap, _ = search(Fraction(2), strictly_below=True)
    print('Ceiling audit:', counts, cap)
    assert counts == [1, 2, 4, 5, 5, 6, 16, 19, 6, 4, 2]
    assert cap == Fraction(36372480, 18186259)
    threshold = cap / (2-cap)
    limit = threshold.numerator // threshold.denominator
    solutions = set()
    for a in range(1, limit.bit_length()):
        dyadic = 2**a
        counts, _, matches = search(Fraction(2*dyadic,dyadic+1))
        solutions.update(dyadic*prod(rows) for rows in matches)
        print(f'a={a}: {sum(counts)} prefixes, {sorted(matches)}')
    assert solutions == {6, 60, 90, 87360}
    print('Solutions:', sorted(solutions))
