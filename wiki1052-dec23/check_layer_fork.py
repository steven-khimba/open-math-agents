"""Exact controls for LayerFork. All subsets of forest edges on the five examples."""
from fractions import Fraction
from collections import Counter
from itertools import product
from math import gcd, prod
from sympy import divisors, factorint, n_order, isprime, totient

stats=Counter()
def v2(x): return (x & -x).bit_length()-1
def odd(x): return x>>v2(x)
def omega(x): return sum(factorint(x).values())

def explore(n, test_layers):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    a=v2(n)
    paid={p:{int(q):int(q**e) for q,e in factorint(x+1).items() if q!=2}
          for p,x in X.items()}
    for c in divisors(odd(a)):
        b=a//c
        F={}
        for d in divisors(c):
            F[d]=(2**(b*d)+1)//prod(x for i,x in F.items() if d%i==0)
        index={r:int(n_order(2**b,r))//2 for r in paid[2]}
        data={d:{int(q):int(q**e) for q,e in factorint(x).items()} for d,x in F.items()}
        transfer=prod(v for d,row in data.items() for r,v in row.items() if index[r]!=d)
        assert c%transfer==0
        # Enumerate reachable forests once, merging choices outside their rows.
        todo={frozenset()}
        seen=set()
        while todo:
            edges=todo.pop()
            if edges in seen: continue
            seen.add(edges)
            par=dict(edges)
            rows=set(par)|{2}
            todo.update(edges|{(r,v)} for v in rows for r in paid[v] if r not in rows)
            outs={v:prod(w for r,w in paid[v].items() if par.get(r)!=v) for v in rows}
            Q=prod(outs.values())
            J=prod(X[r]//paid[v][r] for r,v in par.items())
            assert 2*Q>J
            stats['forests and decompositions']+=1
            stats['extra inputs']+=J>1
            paths={}
            for r in par:
                x=r
                path=[]
                while x!=2:
                    path.append(x)
                    x=par[x]
                paths[r]=tuple(path[::-1])
            group={r:index[p[0]] for r,p in paths.items()}
            test_layers(X,par,group,paid,outs,F,index,data,J,Q,b,c)
            for Z in sorted({3}|{X[r] for r in par}):
                T0=U0=1
                boundary=set()
                for d in F:
                    high={v for v in par if group[v]==d and X[v]>Z}
                    path=max((paths[v] for v in high),key=len,default=())
                    if not high.issubset(path):
                        stats['forked layers']+=1
                        continue
                    side={q for q,v in par.items() if group[q]==d and (v==2 or v in path) and q not in path}
                    assert not side.intersection(boundary)
                    boundary.update(side)
                    assert all(X[q]<=Z for q in side)
                    P=data[d][path[0]] if path else 1
                    C=F[d]//P
                    U=1
                    u=b*int(totient(d))
                    ratio=Fraction(F[d],2**u)
                    increments=[]
                    for i,v in enumerate(path):
                        assert X[v]%P==0
                        U*=X[v]//P
                        assert X[v]*C==ratio*U*Fraction(2)**u
                        assert ratio==Fraction(F[d],2**(b*int(totient(d))))+sum(increments)
                        increments.append(Fraction(C,U)*Fraction(2)**(-u))
                        ratio*=Fraction(X[v]+1,X[v])
                        P=paid[v][path[i+1]] if i+1<len(path) else 1
                        C*=odd(X[v]+1)//P
                        u-=v2(X[v]+1)
                    assert C==ratio*U*Fraction(2)**u
                    denom=prod(paid[par[q]][q] if par[q]!=2 else data[d][q] for q in side)
                    assert C%denom==0
                    T0*=C//denom
                    U0*=U
                    stats['nonempty path layers' if path else 'empty layers']+=1
                assert (c*Q)%T0==0 and (c*J)%U0==0
                terminals=set()
                for v in boundary:
                    while v in par.values(): v=next(r for r in par if par[r]==v)
                    assert v not in terminals and X[v]<=Z
                    terminals.add(v)
                M=sum(isprime(2**j-1) for j in range(2,(Z+1).bit_length()))
                assert len(boundary)<=M+omega(Q)
                stats['cuts']+=1
                stats['boundary roots']+=len(boundary)

def examples(test_layers=lambda *args: None):
    for n in (6,60,90,87360,146361946186458562560000): explore(n, test_layers)

if __name__ == '__main__':
    examples()
    print('unitary perfect examples',dict(stats))

if __name__ == "__main__":
    stats.clear()

# Composite odd integers are allowed here only to test the rounding identities.
# Decompose the complete path by taking the odd part at each step, optionally
# peeling off a small extra odd factor. Test before and after the dirty steps.
    for g in range(58,171):
        for rad in (1,3,5,15,21,105):
            N=g*int(totient(rad))
            F={}
            for d in divisors(rad):
                F[d]=(2**(g*d)+1)//prod(x for i,x in F.items() if d%i==0)
            L=F[rad]
            if L<2**N:
                for j in range(1,g-1):
                    v=g+j
                    assert (L>>(N-v))+1==1+2**j*(2**g-1)
                    stats['negative block digits']+=1
            for peel in (0,1):
                C=1
                X=L
                u=N
                while X>1:
                    t=v2(X+1)
                    for v in range(max(u-t+1,(g+3)//4),min(u,g//2)+1):
                        y=X if v==u else (X+1)>>(u-v)
                        assert (y%2==1)==(v==u)
                        if y*C==2**v:
                            assert C==1 and odd(X+1)==1 and L<2**N
                            stats['even exception']+=1
                        else:
                            assert y==(2**v)//C+1
                            stats['rounded with multiplier' if C>1 else 'rounded unit']+=1
                    X=(X+1)>>t
                    u-=t
                    if peel:
                        for q in (3,5,7,11,13,17,19):
                            if X%q==0 and X>q and C<8192:
                                C*=q
                                X//=q
                                break
        if g%28:
            assert sum((1+2**j*(2**g-1))%29==0 for j in range(1,g-1))>=2
            stats['mod 29']+=1
        else:
            A=2**(g//7)
            x=A**8-A+1
            f=A*A-A+1
            assert x%f==0 and gcd(x//f,f)==1 and 1<f<x
            stats['coprime factorisations']+=1
    print('synthetic checks',dict(stats))
