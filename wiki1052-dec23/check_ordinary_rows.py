"""Finite tests of the arithmetic and counting in the three notes.
The synthetic cases are not claimed to be unitary perfect numbers.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd,prod,isqrt
from random import Random
from sympy import factorint,isprime,n_order

if not __debug__: raise RuntimeError("Enable assertions")
stats=Counter()
def v2(n): return (n & -n).bit_length()-1
def odd(n): return n>>v2(n)

# Direct enumeration of integer square relations with general odd factors.
# Solve for the coprime scale factors from the other variables.
for q,D,e,A,B,j in product([3,5,7,11,13,17,19],range(1,8),range(1,6),range(2,12,2),range(2,9,2),range(7)):
    if A*q<=B: continue
    G=D*q+e
    i=v2(G)
    C=(A*q-B)*2**j+1
    if C!=isqrt(C)**2: continue
    g=gcd(C,odd(G)**2)
    u=C//g
    f=odd(G)**2//g
    assert u*G**2==2**(2*i)*f*C
    N=f*A*2**(2*i+j)-u*D**2*q
    assert (N-2*u*D*e)*q==f*2**(2*i)*(B*2**j-1)+u*e**2
    assert N>2*u*D*e and (N-u*D*e)%2**i==0
    assert N-u*D*e>=2**i
    stats['paired identities']+=1
    stats['unequal odd factors']+=int(f!=u)
    for k in [3,6,9,12]:
        x=q*(f*2**k-D)-e
        m=gcd(x,A*q-B)
        assert (B*f*2**k-(B*D+A*e))%m==0
        stats['nontrivial common moduli']+=int(m>2)

for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    O=set(X)-{2}
    reps={q for q in O if X[q]>q}
    roots=reps|{q for q in O if (X[2]+1)%q==0}
    t={p:v2(X[p]+1) for p in O}
    U={p:prod(gcd(X[p]+1,X[q]) for q in reps) for p in O}
    kids={p:{q for q in O-roots if (X[p]+1)%q==0} for p in O}
    def tree(p):
        return {p}.union(*(tree(q) for q in kids[p]))
    trees={p:tree(p) for p in roots}
    assert set().union(*trees.values())==O and sum(map(len,trees.values()))==len(O)
    for dels in product(*(sorted(v for v in group if t[v]==max(t[w] for w in group)) for group in trees.values())):
        charged={p for p in O if U[p]>1 or (t[p]>=9 and p not in dels)}
        passive={p for p,group in trees.items() if not (group&charged) and p not in reps and
                 all(kids[v] or t[v]>=9 for v in group)}
        # Also test initial denominators by setting aside simple paths at all sizes.
        eligible=[p for p,group in trees.items() if p not in reps and all(
             U[v]==1 and len(kids[v])<=1 and (t[v]<=8 or not kids[v]) for v in group)]
        assert passive<=set(eligible)
        for mask in product([0,1],repeat=len(eligible)):
            removed={p for p,m in zip(eligible,mask) if m}
            V=set().union(*(trees[p] for p in removed))
            val=Q(1,2)*prod(Q(X[v]+1,X[v]) for v in V)
            assert (2*prod(removed))%val.denominator==0
            active=O-V
            links={p:next(iter(kids[p])) for p in active if t[p]<=8 and U[p]==1 and len(kids[p])==1}
            paths=[[2]]
            for p in active-set(links.values()):
                path=[p]
                while path[-1] in links: path.append(links[path[-1]])
                paths.append(path)
            paths.sort(key=lambda path:X[path[-1]])
            assert sum(map(len,paths))==len(active)+1
            for path in paths:
                p=path[-1]
                before=val.denominator
                assert val<1 and X[p]+1<=6*len(paths)*before
                if p!=2 and t[p]<=8 and U[p]==1:
                    assert before%odd(X[p]+1)==0
                val*=prod(Q(X[v]+1,X[v]) for v in path)
                assert (before*X[path[0]])%val.denominator==0
                if p!=2 and t[p]<=8 and U[p]==1:
                    assert (before*X[path[0]]//odd(X[p]+1))%val.denominator==0
                stats['prefix steps']+=1
            assert val==1
            stats['complete accounting replays']+=1

# Test the forest counts without hiding any constant-size exceptions.
rng=Random(1052)
for _ in range(5000):
    m=rng.randrange(1,60)
    kids={i:[] for i in range(m)}
    for j in range(1,m):
        if rng.randrange(5): kids[rng.randrange(j)].append(j)
    roots=m-sum(map(len,kids.values()))
    s1=sum(max(int(len(kids[i])<2),rng.randrange(3)) for i in range(m))
    s0=rng.randrange(30)
    assert m<=2*s1-roots and roots<=s1
    t0=rng.randrange(s0+2*roots+1)
    r0=s0+2*roots+t0
    r1=s1+2*(m-roots)+m
    b=r0-t0
    assert r0+r1<=2*s0+7*s1-roots and b<=s0+2*roots
    stats['forest counts']+=1

# Candidate tops generated independently, then compare orders to direct division.
tops=set()
for t in range(2,24):
    if not isprime(2**t-1): continue
    def visit(p,depth,seen):
        if isprime(p): tops.add(p)
        if depth:
            for g in range(1,9):
                z=(p<<g)-1
                fac=factorint(z)
                if len(fac)!=1: continue
                q=next(iter(fac))
                if q in seen: continue
                if fac[q]>1: stats['intermediate proper powers']+=1
                visit(z,depth-1,seen|{q})
    visit(2**t-1,4,{2**t-1})
for p in tops:
    r=int(n_order(2,p))
    if r%2: continue
    m=r//2
    assert pow(2,m,p)==p-1
    for A in [8,64,512]:
        hits=[a for a in range(A,2*A+1) if pow(2,a,p)==p-1]
        assert hits==[a for a in range(A,2*A+1) if a%m==0 and a//m%2]
        assert len(hits)<=2*A//m
        stats['order interval comparisons']+=1
        stats['positive interval hits']+=len(hits)
l=1+1/Q(53949,100000)
assert 1+l<l*l
# Exact rational certificate for κ>0.06801.
assert ((1+l)**6*l**2)**6801<2**100000
stats['candidate tops']=len(tops)
# Whole payment to an unsplit power at 17+1=2*3^2. The two
# choices of Q change the partition while preserving the identities.
for start in range(3,3500,2):
    if not isprime(start): continue
    chain=[start]
    used={start}
    while len(chain)<8:
        y=odd(chain[-1]+1)
        if y==1: break
        f=factorint(y)
        if len(f)!=1 or next(iter(f)) in used: break
        chain.append(y)
        used.update(f)
    if odd(chain[-1]+1)!=1: continue
    proper=[i for i,z in enumerate(chain) if not isprime(z)]
    if not proper: continue
    for bits in product([0,1],repeat=len(proper)):
        cuts=[0]+[j for j,d in zip(proper,bits) if d]+[len(chain)]
        for lo,hi in zip(cuts,cuts[1:]):
            block=chain[lo:hi]
            T=sum(v2(z+1) for z in block)
            transfer=chain[hi] if hi<len(chain) else 1
            assert block[0]*prod(Q(z+1,z) for z in block)==transfer*2**T
            assert transfer<block[0]
        stats['local choices with unsplit powers']+=1
assert stats['local choices with unsplit powers']>0
assert ((1+l)**2*l)**1849<2**10000

print(dict(stats))
