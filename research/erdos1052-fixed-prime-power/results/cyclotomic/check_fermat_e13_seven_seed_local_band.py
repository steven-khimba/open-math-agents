"""First-supplier subset-cap test after a numerical frontier cutoff."""

from fractions import Fraction as F
from itertools import combinations
from math import prod
from sys import argv

PROFILES = {
    13: (F(19683, 16384), (5, 7, 13, 17, 19, 103, 617, 398581), 40),
    19: (F(4782969, 4194304), (5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917), 50),
}
R, core, min_height = PROFILES[int(argv[4]) if len(argv)>4 else 13]
CORE = frozenset(core)
K=int(argv[2]) if len(argv)>2 else 80
L=R-F(1,2**K)
CUTOFF=int(argv[3]) if len(argv)>3 else 3000000000000000000


def C(p):
    return F(p+1,p-1)


def candidate(p):
    if p<2 or p%2==0:
        return p==2
    t,e=p-1,0
    while t%2==0:
        t//=2
        e+=1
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


def terminal_height(p):
    ordinary_shift = p-1
    valuation = 0
    while ordinary_shift%2==0:
        valuation += 1
        ordinary_shift //= 2
    for height in range(min_height,valuation-1):
        if pow(2,2**height,p)==p-1:
            return height
    return None


terminal_candidates_tested = 0


def upper(A,open_primes,remaining,last):
    global terminal_candidates_tested
    k=len(open_primes)
    if A>=L:
        return None, None, None
    lower=max(last+1,int(A/(R-A))+1)
    higher=int(1+2*R*k/(L-A))
    if lower>higher:
        return A, higher, []
    if not all(2*p*lower-1>higher for p in open_primes):
        return None,higher,None
    paths=[]
    for size in range(1,k+1):
        for subset in combinations(range(k),size):
            D=prod(open_primes[i] for i in subset)
            mask=sum(1<<i for i in subset)
            for charge in range(remaining+2):
                value=2*3**charge*D
                while value<=lower:value*=2
                while value-1<=higher:
                    p=value-1
                    if p not in CORE and candidate(p):
                        if charge:
                            terminal_candidates_tested += 1
                            height=terminal_height(p)
                            if height is not None:
                                print("eligible charged terminal",p,"height",height)
                                return None,higher,None
                        if charge<=remaining:
                            paths.append((p,mask,charge,C(p)))
                    value*=2
    dp={(0,0): F(1)}
    for _,mask,charge,path in paths:
        for (used,cost),cap in list(dp.items()):
            if used&mask or cost+charge>remaining:
                continue
            index=(used|mask,cost+charge)
            dp[index]=max(dp.get(index,F(0)),cap*path)
    tail=C(higher+1)
    return A*max(v*tail**(k-bin(mask).count('1')) for (mask,_),v in dp.items()), higher, paths


closed = 0
tested = 0
nodes = 0
largest = 0
BIG = 2**100


def close(A,open_primes,remaining,last):
    global largest,nodes
    nodes += 1
    if A>=R:
        return True
    if nodes>100000:
        return False
    bound,end,paths=upper(A,open_primes,remaining,last)
    if end is None or end>=BIG or bound is None:
        return False
    largest=max(largest,end)
    if bound<L:
        return True
    for p,mask,charge,_ in sorted(paths):
        next_slots=tuple(root for i,root in enumerate(open_primes) if not mask>>i&1)+(p,)
        if not close(A*F(p+1,p),next_slots,remaining-charge,p):
            return False
    return True


for line in open(argv[1]):
    if not line.startswith("Unresolved"):
        continue
    tag,content=line.strip().split(" open ",1)
    roots,content=content.split(" remaining charge ",1)
    ch,raw=content.split(" gain ",1)
    A=F(raw)
    if close(A,tuple(map(int,roots.split())),int(ch),CUTOFF):
        closed+=1
    else:
        print(tag,"not closed")
    tested+=1
print("tested",tested,"closed",closed,"nodes",nodes,"largest required floor",largest,
      "tested charged suppliers",terminal_candidates_tested)
