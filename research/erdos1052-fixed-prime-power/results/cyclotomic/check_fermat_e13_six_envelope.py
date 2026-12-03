"""Exact positive-lane search for 3^11 Fermat packets with at most four leaves."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod
import sys

CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
R = F(19683, 16384)
GAP_BITS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
LOW = R - F(1, 2**GAP_BITS)
DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 4
LATE_CUTOFF = int(sys.argv[3]) if len(sys.argv) > 3 else 1120000000000000000
assert GAP_BITS >= 58
assert LATE_CUTOFF > 2**59


@lru_cache(None)
def prime(p):
    if p < 5:
        return False
    if p % 2 == 0:
        return p == 2
    if p < 10**6:
        return all(p % divisor for divisor in range(3, isqrt(p) + 1, 2))
    odd_part = p - 1
    exponent = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        exponent += 1
    # Retain every probable prime, so only compositeness witnesses
    # can prune a genuine candidate.
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        residue = pow(base, odd_part, p)
        if residue in (1, p - 1):
            continue
        for _ in range(exponent - 1):
            residue = residue * residue % p
            if residue == p - 1:
                break
        else:
            return False
    return True


def gain(p):
    return F(p + 1, p)


def path(p):
    return F(p + 1, p - 1)


@lru_cache(None)
def leaf_path_upper(p, depth):
    if depth == 0:
        return path(p)
    # Any mixed supplier has a second ordinary factor at least 11.
    options = [path(22 * p - 1)]
    for multiplier in (2, 4, 6, 8, 12, 16, 18):
        supplier = multiplier * p - 1
        if supplier not in CORE and prime(supplier):
            options.append(leaf_path_upper(supplier, depth - 1))
    return gain(p) * max(options)




@lru_cache(None)
def q_charge(p):
    z = p + 1
    count = 0
    while z % 3 == 0:
        count += 1
        z //= 3
    return count


@lru_cache(None)
def charge_caps(p, sibling_floor, depth):
    """Charge-indexed gain bounds on disjoint initial unary portions."""
    charge = q_charge(p)
    result = [F(0)]*9
    if charge > 8:
        return tuple(result)
    if depth == 0:
        result[charge] = path(p)
        return tuple(result)
    bound = min(2*sibling_floor*p-1, LATE_CUTOFF+1)
    result[charge] = gain(p) * path(bound)
    for j in range(9-charge):
        value = 2*p*3**j
        while value-1 < bound:
            parent = value-1
            if parent not in CORE and prime(parent):
                prior = charge_caps(parent,sibling_floor,depth-1)
                for k, upper in enumerate(prior[:9-charge]):
                    result[k+charge]=max(result[k+charge],gain(p)*upper)
            value *= 2
    return tuple(result)


leaves = sorted({
    2**b*3**j-1
    for b in range(1,60) for j in range(9)
    if 3 < 2**b*3**j-1 <= 2**59
    and 2**b*3**j-1 not in CORE and prime(2**b*3**j-1)
})
basic_caps = {p:leaf_path_upper(p,4) for p in leaves}
assert prod(sorted(basic_caps.values(),reverse=True)[:2])+F(16,879)<LOW
assert F(1,2**GAP_BITS)+F(12,2**40)<F(1,2**36)
assert F(1,2**GAP_BITS)+F(8,2**54)<F(1,2**50)
assert F(1,2**GAP_BITS)+F(4,2**59)<F(1,2**56)


@lru_cache(None)
def suffix_upper(after,count):
    return prod(sorted((basic_caps[p] for p in leaves[after:]),reverse=True)[:count])


def initial(prefix=(), budget=8, current_gain=F(1), after=0):
    remaining = 6-len(prefix)
    if not remaining:
        yield prefix
        return
    if len(leaves)-after < remaining or current_gain * suffix_upper(after,remaining)<LOW:
        return
    for i,p in enumerate(leaves[after:],after):
        if len(prefix)==2 and p>=880:
            break
        if len(prefix)==3 and p>2**40:
            break
        if len(prefix)==4 and p>2**54:
            break
        cost=q_charge(p)
        if cost<=budget:
            yield from initial(prefix+(p,),budget-cost,current_gain*basic_caps[p],i+1)


survivors=[]
baseline=0
for tup in initial():
    if prod(basic_caps[p] for p in tup)<LOW:
        continue
    baseline+=1
    caps=[charge_caps(p,min(set(tup)-{p}),DEPTH) for p in tup]
    if prod(max(row) for row in caps)<LOW:
        continue
    dynamic=[F(1)]+[F(0)]*8
    for row in caps:
        dynamic=[max(dynamic[k-j]*row[j] for j in range(k+1)) for k in range(9)]
    if max(dynamic)>=LOW:
        survivors.append(tup)

print("leaves",len(leaves),"baseline",baseline,"envelope",len(survivors))
for row in survivors:
    print(*row)
