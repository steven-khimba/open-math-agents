"""Finite controls for LayerForest.md. Run from this directory."""
from ast import parse, literal_eval, Assign
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
from random import Random
from sympy import divisors, n_order, totient

known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
counts = dict(choices=0, splits=0, groups=0, exact=0, synthetic=0, branches=0, unary=0)
def ht(x):
    return x.numerator*x.denominator

def linear(G, kids, X, A, B, t):
    terms = {}
    den = prod(A[v] for v in G)
    cost = den*prod(B[v] for v in G)
    y = {v:Q(1,X[v]+1) for v in G}
    S = sum(y.values(),Q(0))
    def visit(v):
        assert X[v]+1 == Q(A[v]*2**t[v],B[v])*prod(X[q] for q in kids[v])
        if len(kids[v])>1:
            counts['branches'] += 1
            return Q(0),0
        if not kids[v]:
            return y[v],t[v]
        counts['unary'] += 1
        z,e = visit(kids[v][0])
        return Q(B[v],2**t[v]*A[v])*z,e+t[v]
    for v in G:
        l,e = visit(v)
        h = l*den*2**e
        assert h.denominator==1 and 0<=h<=cost and 0<=l<=y[v]
        if S<Q(1,2):
            assert y[v]-l <= (y[v]*S if l else 8*cost*S*S)
        terms[v] = l
    assert prod(1/(1-u) for u in y.values())>=1+S+S*S/2
    return sum(terms.values(),Q(0))

for f in known:
    a = f[2]
    X = {p:p**e for p,e in f.items()}
    odd = sorted(set(f)-{2})
    def pay(p,q):
        k,v = 1,X[p]+1
        while v%q==0:
            k*=q
            v//=q
        return k
    M = {q:max(pay(p,q) for p in f) for q in odd}
    W = prod(X[q]//M[q] for q in odd)
    t = {p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in odd}
    for choice in product(*[[p for p in f if pay(p,q)==M[q]] for q in odd]):
        counts['choices'] += 1
        parent = dict(zip(odd,choice))
        kids = {v:[q for q in odd if parent[q]==v] for v in f}
        A = {v:(X[v]+1)//(2**t[v]*prod(M[q] for q in kids[v])) for v in odd}
        B = {v:prod(X[q]//M[q] for q in kids[v]) for v in odd}
        for c in divisors(a):
            if c%2==0:
                continue
            counts['splits'] += 1
            b = a//c
            F = {}
            total = 1
            seen = set()
            for d in divisors(c):
                counts['groups'] += 1
                F[d] = (2**(b*d)+1)//prod(x for i,x in F.items() if d%i==0)
                roots = [r for r in kids[2] if int(n_order(2**b,r))==2*d]
                G = list(roots)
                for v in G:
                    assert v not in seen
                    seen.add(v)
                    G.extend(kids[v])
                H = prod(X[r] for r in roots)
                total *= ht(Q(H,F[d]))*prod(A[v]*B[v] for v in G)
                linear(G,kids,X,A,B,t)
                L = Q(2**(b*int(totient(d))),F[d])
                abundance = prod(Q(X[v]+1,X[v]) for v in G)
                assert abundance == Q(2**sum(t[v] for v in G),H)*prod(Q(A[v],B[v]) for v in G)
                for mask in range(1,1<<len(G)):
                    O = {v for i,v in enumerate(G) if mask>>i&1}
                    if prod(Q(X[v]+1,X[v]) for v in O)==L:
                        counts['exact'] += 1
                        assert all(set(kids[v])<=O for v in O)
                        linear(O,kids,X,A,B,t)
            assert total<=W**3*c**2

rng = Random(1052)
for i in range(300):
    G = list(range(1+i%18))
    kids = {v:[] for v in G}
    for v in G[1:]:
        kids[v-1 if i%2 else rng.randrange(v)].append(v)
    A = {v:rng.choice([1,3,5]) for v in G}
    B = {v:1 for v in G}
    t = {v:rng.randrange(1,5) if kids[v] else rng.randrange(12,40) for v in G}
    X = {}
    for v in reversed(G):
        if kids[v] and X[kids[v][0]]%3==0:
            B[v]=3
        X[v] = 2**t[v]*A[v]*prod(X[q] for q in kids[v])//B[v]-1
    linear(G,kids,X,A,B,t)
    counts['synthetic'] += 1
print(counts)
