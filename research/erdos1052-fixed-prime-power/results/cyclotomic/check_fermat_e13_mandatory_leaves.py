"""Charge-indexed path envelope for arbitrary leaf count in the pure 3^13 packet."""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

FLOOR = 64546654221975470758
CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
R = F(19683,16384)
LOW = R-F(1,2**128)
GAMMA = {1:F(2), 2:F(13,8), 3:F(5,4), 4:F(29,16)}
CHARGED = F(3,2)
DEPTH = 4


def check_transition(g,h,m):
    quadratic = g*m-h-m
    linear = m+2-2*g
    assert min(quadratic,linear) >= 0
    assert quadratic*49 + linear*7 + h-2 >= 0


for residue,g in GAMMA.items():
    for m in (2,8):
        successor = (m*residue-1)%5
        if successor:
            check_transition(g,GAMMA[successor],m)
for g in tuple(GAMMA.values())+(CHARGED,):
    check_transition(g,CHARGED,6)
    check_transition(g,F(2),10)
check_transition(CHARGED,F(2),4)


@lru_cache(None)
def prime_candidate(p):
    if p < 5 or p%2 == 0:
        return False
    if p < 10**6:
        return all(p%d for d in range(3,isqrt(p)+1,2))
    t,e=p-1,0
    while t%2==0:
        t//=2
        e+=1
    # Retain all probable primes. Only compositeness can prune.
    for b in (2,3,5,7,11,13,17,19,23,29,31,37):
        res=pow(b,t,p)
        if res in (1,p-1):
            continue
        for _ in range(e-1):
            res=res*res%p
            if res==p-1:
                break
        else:
            return False
    return True


def charge(p):
    z,result=p+1,0
    while z%3==0:
        z//=3
        result+=1
    return result


def C(p,gamma=F(2)):
    return 1+gamma/(p-1)


def sharp_path(p):
    return C(p,CHARGED if p%3==2 else GAMMA[p%5])


@lru_cache(None)
def recorded_path(p,depth,sibling_floor=11):
    j=charge(p)
    result=[F(0)]*9
    if j>8:
        return tuple(result)
    if depth==0:
        result[j]=sharp_path(p)
        return tuple(result)
    stop=min(2*sibling_floor*p-1,FLOOR+1)
    gain=F(p+1,p)
    result[j]=min(sharp_path(p),gain*C(stop))
    for k in range(9-j):
        value=2*p*3**k
        while value-1<stop:
            parent=value-1
            if parent not in CORE and prime_candidate(parent):
                for cost,upper in enumerate(recorded_path(parent,depth-1,sibling_floor)[:9-j]):
                    result[j+cost]=max(result[j+cost],gain*upper)
            value*=2
    return tuple(result)


LEAVES=sorted({
    2**b*3**j-1
    for b in range(1,FLOOR.bit_length()+1)
    for j in range(9)
    if 3<2**b*3**j-1<=FLOOR and 2**b*3**j-1 not in CORE
    and prime_candidate(2**b*3**j-1)
})


def gain_without(blocked):
    queue=[F(1)]+[F(0)]*8
    for p in LEAVES:
        if p in blocked:
            continue
        row=recorded_path(p,DEPTH)
        queue=[max(queue[j],max(queue[j-d]*row[d] for d in range(j+1)))
               for j in range(9)]
    neutral=1/(1-F(8,3*(FLOOR-1)))
    charged=C(FLOOR+1,CHARGED)
    return max(upper*charged**(8-j)*neutral for j,upper in enumerate(queue))


print("Possible low leaves",len(LEAVES))
for blocked in ((11,), (23,31,47)):
    cap=gain_without(blocked)
    assert cap<LOW
    print("Blocked leaves",blocked,"exact cap",cap,"decimal cap",float(cap))


# Bound the third leaf after the first two have been forced.
# Both retained paths can use the other leaf as their mixed-sibling
# floor, and deleting the remaining leaves uses a geometric tail.
for second in (23,31,47):
    left=recorded_path(11,DEPTH,second)
    right=recorded_path(second,DEPTH,11)
    retained=max(a*b for i,a in enumerate(left) for j,b in enumerate(right) if i+j<=8)
    reserve=8-charge(11)-charge(second)
    coefficient=R*(CHARGED*reserve+F(8,3))
    assert retained<LOW
    # From LOW <= retained + coefficient/(p3-1).
    upper=int(1+coefficient/(LOW-retained))
    print("First two leaves",11,second,"third leaf <=",upper)
