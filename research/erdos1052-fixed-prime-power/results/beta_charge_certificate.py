"""Exact arithmetic for the 5^e odd-exponent, three-forest charge ledger."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod

STEMS = (
    (7, 13, 103),
    (19, 37, 73),
    (31, 61),
    (79, 157, 313),
    (127,),
    (199, 397),
    (499,),
)
UPPER_LEAF = tuple(Q(n, 10**10) for n in (
    12442626984, 10970178207, 10515238414, 10228311408,
    10084701677, 10076379778, 10035127455,
))
OTHER_LEAF_CAP = Q(10037290365, 10**10)
DELTA = Q(1, 4096)
DELTA_PLUS = DELTA + Q(1, 2**25)
MASKS = range(128)


def v(n, p):
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def rho(primes):
    return prod(Q(p + 1, p) for p in primes)


def h(p):
    return Q(p + 1, p - 1)


def members(mask):
    return tuple(p for i, block in enumerate(STEMS) if mask >> i & 1 for p in block)


RHO = tuple(rho(members(mask)) for mask in MASKS)
COST5 = tuple(sum(v(p + 1, 5) for p in members(mask)) for mask in MASKS)
COST2 = tuple(sum(v(p + 1, 2) for p in members(mask)) for mask in MASKS)
CHAIN_CAP = tuple(prod(UPPER_LEAF[i] for i in range(7) if mask >> i & 1) for mask in MASKS)


def normalizations(j, side):
    # A forest ratio is 5**j / 2**i, divided by A_sign / 2**m.
    # Its normalized value is between 1/2 and 2, forcing one of these two i.
    k = (5**j).bit_length() - 1
    lo = 1 - DELTA if side == "-" else 1
    hi = Q(3, 2) if side == "-" else Q(3, 2) * (1 + DELTA_PLUS)
    return tuple((Q(5**j, 2**i), i) for i in (k, k+1) if lo <= Q(5**j, 2**i) <= hi)


def pure_root_bound(cap, used):
    # Cost-1 roots are 19 and 79, followed by roots >=1279. Cost2-4
    # roots are >=199,499,1249 respectively. A repeated lower bound
    # at a larger cost safely overcounts distinct roots.
    allowed = [p for p in (19, 79) if p not in used]
    available_one = allowed + [1279] * cap
    best = Q(1)
    for count1 in range(cap + 1):
        for count2 in range((cap - count1)//2 + 1):
            for count3 in range((cap - count1 - 2*count2)//3 + 1):
                for count4 in range((cap - count1 - 2*count2 - 3*count3)//4 + 1):
                    candidate = (prod(map(h, available_one[:count1])) * h(199)**count2
                                 * h(499)**count3 * h(1249)**count4)
                    best = max(best, candidate)
    return best


def verify_small_charges():
    assert all(
        all(all(p % d for d in range(2, isqrt(p) + 1)) for p in block)
        and all((parent + 1) % child == 0 for child, parent in zip(block, block[1:]))
        for block in STEMS
    )
    for j in (2, 3, 5, 6):
        assert not normalizations(j, "-") and not normalizations(j, "+")
    tail = Q(3072, 3071)
    one_low = Q(5, 4)/(1+DELTA_PLUS)
    one_high = Q(5, 4)/(1-DELTA)
    assert h(31)*h(127)*tail*h(19) < one_low
    assert min(RHO[1]*rho(block) for block in STEMS[1:6]) > one_high
    assert COST5[1 << 6] > 1
    assert RHO[1]*h(823)*tail*h(1279) < one_low

    four_low = Q(625, 512)/(1+DELTA_PLUS)
    four_high = Q(625, 512)/(1-DELTA)
    assert RHO[1] > four_high
    common = h(127)*tail
    g19, g31, g79 = (rho(STEMS[i]) for i in (1, 2, 3))
    assert h(31)*common*pure_root_bound(4, {19}) < four_low
    assert g19*h(1459)*common*pure_root_bound(3, {19}) < four_low
    assert g19*g31*h(1459)*h(487)*common*pure_root_bound(3, {19,79}) < four_low
    assert g19*g31*g79*h(1459)*h(487)*h(2503)*common*pure_root_bound(2, {19,79}) < four_low


def partitions(w):
    for jminus in range(7, w-6):
        jplus = w-jminus
        for (r, i), (s, j) in product(normalizations(jminus, "-"), normalizations(jplus, "+")):
            uC = 1+i+j
            capC = 3*Q(2**uC, 4*5**w)
            if capC < 1:
                continue
            for seed5 in ("-", "+"):
                left = tuple(x for x in MASKS if RHO[x] <= r/(1-DELTA) and COST5[x] <= jminus-(seed5=="-"))
                right = tuple(y for y in MASKS if RHO[y] <= s and COST5[y] <= jplus-(seed5=="+"))
                for x,y in product(left,right):
                    if x & y:
                        continue
                    z = 127 ^ x ^ y
                    if 3+COST2[z] <= uC and RHO[z] <= capC:
                        yield jminus, jplus, seed5, x, y, z, r, s, capC


def verify_countermodel():
    # m=1 mod 24, m>=1993 and e sufficiently large odd. A+ carries seed 5.
    row = next(r for r in partitions(35) if r[:6] == (16,19,"+",82,44,1))
    jminus,jplus,_,x,y,z,r,s,c = row
    m, e = 1993, 601
    X = 2**m
    Aminus = X+1-2**((m+1)//2)
    Aplus = X+1+2**((m+1)//2)
    actual = (r*Q(X,Aminus), s*Q(X,Aplus), c/(1+Q(1,5**e)))
    assert all(low < value for low,value in zip((RHO[x],RHO[y],RHO[z]),actual))
    assert all(low < value for low,value in zip((RHO[x],RHO[y],RHO[z]),(r,s,c)))
    assert COST2[x] <= m-37 and COST2[y] <= m-44
    assert COST5[x] <= jminus and COST5[y]+1 <= jplus and COST5[z] <= e-35
    for values in (actual, (r,s,c)):
        need = prod(max(1, value/CHAIN_CAP[mask]) for value,mask in zip(values,(x,y,z)))
        assert need < OTHER_LEAF_CAP
    print("first feasible relaxed charge model: v-=16, v+=19, w=35")
    for mask, label, value in zip((x,y,z),("A-","A+","C/3-ledger"),actual):
        print(label,members(mask),"anchor abundance",float(RHO[mask]),"required",float(value))


if __name__ == "__main__":
    verify_small_charges()
    assert not any(row for w in range(14,35) for row in partitions(w))
    print("verified: each seed charge is at least 7, and their sum is at least 35")
    verify_countermodel()
