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
LATE_CUTOFF = int(sys.argv[3]) if len(sys.argv) > 3 else 3000000000000000000
assert GAP_BITS >= 82
assert LATE_CUTOFF > 2**61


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



S = 2**60
LOW_INT = (LOW.numerator*S+LOW.denominator-1)//LOW.denominator

def rounded(frac):
    return (frac.numerator*S+frac.denominator-1)//frac.denominator

def mul(a,b):
    return (a*b+S-1)//S

def muls(values):
    result=S
    for v in values:
        result=mul(result,v)
    return result

leaves = sorted({
    2**b*3**j-1
    for b in range(1,62) for j in range(9)
    if 3 < 2**b*3**j-1 <= 2**61
    and 2**b*3**j-1 not in CORE and prime(2**b*3**j-1)
})
basic_caps={p:rounded(leaf_path_upper(p,4)) for p in leaves}
assert F(1,2**GAP_BITS)+8*R/2**40 < F(1,2**36)
assert F(1,2**GAP_BITS)+6*R/2**53 < F(1,2**50)
assert F(1,2**GAP_BITS)+4*R/2**59 < F(1,2**56)


@lru_cache(None)
def suffix_upper(after,count):
    return muls(sorted((basic_caps[p] for p in leaves[after:]),reverse=True)[:count])


@lru_cache(None)
def rounded_caps(p,m):
    return tuple(map(rounded,charge_caps(p,m,DEPTH)))


def initial(prefix, budget, current_gain, after):
    remaining=7-len(prefix)
    if not remaining:
        yield prefix
        return
    if len(leaves)-after<remaining or mul(current_gain,suffix_upper(after,remaining))<LOW_INT:
        return
    for i,p in enumerate(leaves[after:],after):
        if len(prefix)==2 and p>{23:717,31:709,47:275}[prefix[1]]:
            break
        if len(prefix)==3 and p>2**40:
            break
        if len(prefix)==4 and p>2**53:
            break
        if len(prefix)==5 and p>2**59:
            break
        cost=q_charge(p)
        if cost<=budget:
            yield from initial(prefix+(p,),budget-cost,mul(current_gain,basic_caps[p]),i+1)


print("leaves",len(leaves),flush=True)
for second in (23,31,47):
    baseline=0
    survivors=0
    for tup in initial((11,second),8-q_charge(11)-q_charge(second),
                       mul(basic_caps[11],basic_caps[second]),leaves.index(second)+1):
        if muls(basic_caps[p] for p in tup)<LOW_INT:
            continue
        baseline+=1
        caps=[rounded_caps(p,min(set(tup)-{p})) for p in tup]
        if muls(max(a) for a in caps)<LOW_INT:
            continue
        dp=[S]+[0]*8
        for row in caps:
            dp=[max(mul(dp[k-j],row[j]) for j in range(k+1)) for k in range(9)]
        if max(dp)>=LOW_INT:
            survivors+=1
            print(*tup)
    print("summary",second,"baseline",baseline,"envelope",survivors,flush=True,file=sys.stderr)
