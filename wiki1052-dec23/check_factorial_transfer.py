"""Accounting and near-dyadic ratio tests for FactorialTransfer.md."""
from collections import Counter
from math import gcd, prod
from fractions import Fraction as R
from itertools import combinations
from sympy import factorint, n_order, totient
from check_layer_fork import examples, v2

counts=Counter()

def test(X,par,group,paid,outs,F,index,data,J,Q,b,c):
    Js=[]
    Vs=[]
    As=[]
    for d in F:
        G={q for q in par if group[q]==d}
        A=prod(R(X[v]+1,X[v]) for v in G)
        S=sum(v2(X[v]+1) for v in G)
        Jd=prod(X[v]//paid[par[v]][v] for v in G)
        V=prod(outs[v] for v in G)*prod(w for r,w in data[d].items() if par.get(r)!=2)
        loss=prod(w for r,w in data[d].items() if par.get(r)==2 and index[r]!=d)
        gain=prod(paid[2][r]//data[d][r] for r in G if par[r]==2)
        N=b*int(totient(d))
        ratio=R(2)**(S-N)*loss*V/(gain*Jd)
        assert A==R(2**N,F[d])*ratio
        counts['identities']+=1
        counts['gained copies']+=gain!=1
        counts['lost copies']+=loss!=1
        counts['extra input groups']+=Jd>1
        Js.append(Jd)
        Vs.append(V)
        As.append(A)
    assert prod(Js)==J and prod(Vs)==Q
    assert all(gcd(r,s)==1 for r,s in combinations(Js,2))
    assert sum(a-1 for a in As)<=1
    counts['forests and decompositions']+=1

examples(test)
print('unitary perfect examples',dict(counts))
counts.clear()
# Synthetic forest of 2^9+1=3^3*19. No claim that it extends to a solution.
test({2:512,3:27,19:19},{3:2,19:2},{3:1,19:9},
     {2:{3:27,19:19},3:{7:7},19:{5:5}},{2:1,3:7,19:5},
     {1:3,3:3,9:57},{3:1,19:9},{1:{3:3},3:{3:3},9:{3:3,19:19}},1,35,1,9)
assert counts['gained copies']==1 and counts['lost copies']==2

# Exercise the exceptional-index rule on synthetic exponent decompositions.
for k in (1,2,4,8,16,32):
    for primes in ((3,19),(3,),(5,),(17,),(3,5),(5,11),(3,5,7,11,13,17,19,29,31,37,41,43,73,109,257)):
        def index(r):
            t=int(n_order(2**k,r))
            return t//2 if t%2==0 else None
        seen=set()
        lost=set()
        for ell in primes:
            for j in range(2,7):
                d=ell**j
                if len(primes)>1 and index(ell)==1:
                    d*=next(r for r in primes if r!=ell)
                    counts['paired choices']+=1
                assert d not in seen
                seen.add(d)
                for q,v in factorint(d).items():
                    if index(q)==d//(q**v):
                        if len(primes)==1:
                            assert index(ell)==1
                        else:
                            assert q!=ell and q not in lost
                            lost.add(q)
                            counts['discarded losses']+=1
                counts['synthetic indices']+=1

# For each integer O<K enumerate the entire interval of J near 2^t O
# at all relevant scales. Even O,J are included for a stronger check.
for K in (4,8,16,32,64,128,256,512,1024,2048):
    pairs=set()
    for O in range(1,K):
        for t in range(-K.bit_length()-1,2*K.bit_length()+2):
            x=R(2)**t*O
            if x<R(1,2) or x>R(2*K*K,O): continue
            lo=x*4*K/(4*K+1)
            hi=x*4*K/(4*K-1)
            for Jd in range(max(1,-(-lo.numerator//lo.denominator)),min((K*K-1)//O,hi.numerator//hi.denominator)+1):
                assert abs(x/Jd-1)<=R(1,4*K)
                if Jd==1: assert x==1
                else: pairs.add((O,Jd))
            counts['dyadic intervals']+=1
    assert len(pairs)<=8*K*K.bit_length()
    counts['exceptional integer pairs']+=len(pairs)
assert counts['discarded losses']>0
print('synthetic counts',dict(counts))
