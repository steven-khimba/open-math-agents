"""Finite exact checks for ChainWidth.md, including incomplete selected forests."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from sympy import factorint

stats=Counter()

def inspect(X,edge,p,arrows,mode):
    verts={q for v,q in arrows}
    children={v:[q for a,q in arrows if a==v] for v in verts|{p}}
    I={q:X[q]//edge[v,q] for v,q in arrows}
    hv={v:int(factorint(edge.get((v,p),1)).get(p,0)) for v in verts}
    if mode=='partial':
        hv={v:(h+1)//2 for v,h in hv.items()}
    O={v:(X[v]+1)//(p**hv[v]*prod(edge[v,q] for q in children[v])) for v in verts}
    C=(X[p]+1)//prod(edge[p,q] for q in children[p])
    assert all(X[v]+1==O[v]*p**hv[v]*prod(X[q]//I[q] for q in children[v]) for v in verts)
    R=F(X[p]*prod(I.values()),p**sum(hv.values())*C*prod(O.values()))
    exact=prod(F(X[v],X[v]+1) for v in verts)
    assert exact==R*F(X[p]+1,X[p]) and F(1,2)<=R<1
    s={}
    c={}
    def explore(v):
        below={v}
        for q in children[v]:
            below |= explore(q)
        s[v]=sum(hv[w] for w in below)
        c[v]=F(prod(I[q] for q in below-{v}),prod(O[q] for q in below))
        return below
    for v in children[p]:
        explore(v)

    def products(rows):
        return [frozenset().union(*terms) for terms in product(*rows)]
    def chains(v):
        return [frozenset([v])]+products([chains(w) for w in children[v]])
    anti=products([chains(v) for v in children[p]])
    def coef(A):
        return (-1)**len(A)*prod(c[v] for v in A)/F(p**sum(s[v] for v in A))
    terms={a:coef(a) for a in anti}
    assert sum(terms.values())==exact
    if all(len(row)<=1 for row in children.values()):
        W0=C*prod(I.values())*prod(O.values())
        assert X[p] <= (256*W0**3)**(len(verts)+1)
        coeff=R.denominator*prod(O.values())
        assert all((coeff*c[v]).denominator==1 for v in verts)
        assert coeff*(1-R)==sum(coeff*c[v]/p**s[v] for v in verts)+coeff*R/X[p]
        stats['single chains']+=1
    stats['forests']+=1
    stats['nontrivial incoming']+=any(i>1 for i in I.values())
    stats['branching forests']+=any(len(children[v])>=2 for v in verts)
    stats['antichains']+=len(terms)
    # Exact cutoffs in units of log(p). Equal exponents stay together.
    limits=sorted({0,*s.values(),max(s.values())+1})
    for lo,hi in combinations(limits,2):
        groups=defaultdict(F)
        for A,co in terms.items():
            if any(s[v]>=hi for v in A):
                continue
            B=frozenset(v for v in A if s[v]>=lo)
            groups[B]+=co
        assert sum(groups.values())==prod(F(X[v],X[v]+1) for v in verts if s[v]<hi)
        groups[frozenset()]-=R
        assert all((-1)**len(B)*co>0 for B,co in groups.items())
        stats['cutoffs']+=1
        stats['grouped signs']+=len(groups)

for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(y+1 for y in X.values())==2*n
    edge={(q,int(r)):int(r**e) for q,y in X.items() for r,e in factorint(y+1).items()}
    for p in X:
        todo={frozenset([(p,q)]) for v,q in edge if v==p and q!=2}
        seen=set()
        while todo:
            arrows=todo.pop()
            if arrows in seen:continue
            seen.add(arrows)
            used={p}|{q for v,q in arrows}
            todo.update(arrows|{(v,q)} for v,q in edge if v in used and q!=2 and q not in used)
            inspect(X,edge,p,arrows,'full')
            if any(edge.get((q,p),1)>=p*p for v,q in arrows):
                inspect(X,edge,p,arrows,'partial')
print(dict(stats))

# A synthetic two-chain example with exact cancellation.  In base 2 take
# (1 - 2^-1)*(1 - sum_{j=2}^N 2^-j) = (1 + 2^{1-N})/4.
# The shallow first chain cannot provide a second large scale.
for N in range(5,81):
    S=[1]
    T=list(range(2,N+1))
    digits=Counter()
    for i,j in product([0]+S,[0]+T):
        digits[i+j]+=(-1)**((i>0)+(j>0))
    digits[0]-=F(1,4)
    digits[N-1]-=F(1,4)
    assert sum(F(c,2**x) for x,c in digits.items())==0
print('two-chain carrying identities',76)

# Exercise the stay-or-advance induction with adversarial choices of moves.
for k in range(1,9):
    for depth in range(1,12):
        points={0}
        for i in range(depth,0,-1):
            L=(16*k)**i
            U=k*L
            H=2
            moved={x+(L-H if j%2 else U+H) for j,x in enumerate(sorted(points))}
            assert len(moved|points)==2*len(points)
            points |= moved
            seq=sorted(points)
            assert all(y-x>=L//2 for x,y in zip(seq,seq[1:]))
        stats['doublings']+=depth
print('synthetic separation steps',stats['doublings'])
