"""Finite local controls, independent of the analytic inputs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod, log2, isclose
from random import Random
from sympy import factorint

stats = Counter()
beta = .36937
for n in [6,60,90,87360,146361946186458562560000]:
    X = {int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    odd = sorted(set(X)-{2})
    t = {p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in odd}
    pay = {(p,q):gcd(x+1,X[q]) for p,x in X.items() for q in odd if (x+1)%q==0}
    incoming = {q:[p for p in X if (p,q) in pay] for q in odd}
    assert all(prod(pay[p,q] for p in incoming[q])==X[q] for q in odd)
    split = {q for q in odd if len(incoming[q])>1}
    seeds = set(incoming_q for p,incoming_q in pay if p==2)
    roots = split|seeds
    whole = {p:[q for q in odd if incoming[q]==[p]] for p in odd}
    owner = {}
    def visit(p,r):
        assert p not in owner
        owner[p]=r
        for q in whole[p]:
            assert X[q]<X[p]
            visit(q,r)
    for r in roots:
        visit(r,r)
    assert set(owner)==set(odd)
    transfers = [(owner[p],q,m) for (p,q),m in pay.items() if p!=2 and q in split]
    for r in roots:
        nodes = [p for p in odd if owner[p]==r]
        assert X[r]*prod(Q(X[p]+1,X[p]) for p in nodes)==(
            prod(m for i,j,m in transfers if i==r)<<sum(t[p] for p in nodes))
    stats['whole trees']+=len(roots)
    stats['loops']+=sum(i==j for i,j,m in transfers)
    for mask in product([0,1],repeat=len(transfers)):
        edges = [e for e,b in zip(transfers,mask) if b]
        levels={}
        while True:
            new = {i:1+max([levels[j] for k,j,m in edges if k==i],default=0)
                   for i in split-levels.keys() if all(j in levels for k,j,m in edges if k==i)}
            if not new:
                break
            levels.update(new)
        if len(levels)<len(split):
            stats['cyclic cuts rejected']+=1
            continue
        stats['acyclic cuts']+=1
        for i in split:
            weights=[log2(m) for k,j,m in edges if j==i]
            h=log2(X[i])
            assert sum(w**beta for w in weights)<=min(h,max(1,len(weights))**(1-beta)*h**beta)+1e-10
    for choice in product(*(incoming[q] for q in odd)):
        stats['choices']+=1
        parent=dict(zip(odd,choice))
        children={p:[q for q in odd if parent[q]==p] for p in X}
        M={q:pay[parent[q],q] for q in odd}
        J={q:X[q]//M[q] for q in odd}
        U={p:prod(m for (k,q),m in pay.items() if k==p and parent[q]!=p) for p in X}
        unselected=prod(U.values())
        assert unselected==prod(J.values())
        seen=set()
        def compress(v,root=False):
            assert v not in seen
            seen.add(v)
            assert X[v]==M[v]*J[v]
            assert X[v]+1==(U[v]*prod(M[w] for w in children[v])<<t[v])
            sub=[compress(w) for w in children[v]]
            D=prod(d for a,d in sub)
            num=(U[v]*prod(a for a,d in sub)<<t[v])-D
            assert num==X[v]*D
            den=D*(1 if root else J[v])
            assert num==den*(X[v] if root else M[v])
            stats['internal divisions']+=int(not root and J[v]>1)
            return num,den
        for v in children[2]:
            compress(v,True)
            stats['reached trees']+=1
        stats['unreached vertices']+=len(odd)-len(seen)
        assert unselected**2 % prod(U[v]*(J[v] if parent[v]!=2 else 1) for v in seen)==0
        assert prod(M[v] for v in children[2])*U[2]==X[2]+1
        lhs=sum(log2(U[v])**beta+(0 if parent[v]==2 else log2(J[v])**beta) for v in seen)
        assert lhs<=2*sum(log2(m)**beta for (p,q),m in pay.items() if parent[q]!=p)+1e-10

for length in range(1,5):
    for cs in product([2,4,6,10],repeat=length):
        for slot,j in product(range(length),[3,5,9]):
            A,B,D=1,0,1
            for i,c in enumerate(cs):
                A,B,D=c*A,c*B+D,D*(j if i==slot else 1)
                assert B+D<=A*D
            for z in [3,7,31]:
                u,v=4,8
                y=Q(A*(1+u*(z-1))-B,D)
                if A-B==D:
                    assert 1+v*(y-1)==1+Q(A,D)*u*v*(z-1)
                    stats['fixed merges']+=1
                if y.denominator==1:
                    for q in [3,5,7,11,13]:
                        if (y-1)%q==0 and (z-1)%q==0:
                            assert (A-B-D)%q==0
                            stats['common modulus with divisor']+=int(D%q==0)
                        if A-B==D and (y-1)%q==0 and A%q:
                            assert (z-1)%q==0
                            stats['modulus transfers']+=1
# Two genuine consecutive divisions, with full powers 5^2 and 3^2.
assert (2*13-1)//5==5 and (2*5-1)//3==3
for P,B,b,U,v,h in product([3,5,7],[1,2,4],[0,1,2],[2,4],[1,2,3],range(6)):
    if b>=B or v>=U: continue
    R=U-v
    power=U*2**h*(B*P-b-1)+R
    C=U*2**h*(b+1)-R
    assert C>0 and power+C==U*B*2**h*P
    stats['two cuts']+=1

# Test the weighted path recurrence with parallel edges and arbitrary branching.
rng=Random(1052)
for _ in range(500):
    N=rng.randrange(1,22)
    edges=[(rng.randrange(j),j,rng.randrange(2,100)) for j in range(1,N)
           for _ in range(rng.randrange(6))]
    L=[0]*N
    bound=[1]*N
    cost=[rng.randrange(6) for _ in range(N)]
    C=2
    rows=[[] for _ in range(N)]
    for j in range(N):
        col=[(i,x) for i,k,x in edges if k==j]
        H=sum(x for i,x in col)+1
        for i,x in col:
            r=(x/H)**beta
            rows[i].append((j,r))
            L[j]+=r*(1+C*L[i])
        bound[j]=(1+C)*max(1,len(col))**(1-beta)*max([bound[i] for i,x in col],default=1)
        assert L[j]<=bound[j]
    y=[0]*N
    for i in reversed(range(N)):
        y[i]=C*(cost[i]+sum(r*y[j] for j,r in rows[i]))
    assert isclose(sum(r*y[j] for row in rows for j,r in row),C*sum(x*c for x,c in zip(L,cost)))
    stats['synthetic directed acyclic graphs']+=1
print(dict(stats))
