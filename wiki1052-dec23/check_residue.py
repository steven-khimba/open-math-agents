"""Integer-only tests of ResidueGrowth.md, including the potential comparison."""
from math import prod
from collections import Counter
from sympy import factorint, primerange
from itertools import product
from pathlib import Path
import ast
stats=Counter()

def test(X, incoming, nextX, I, II, D, DD, z, b, h, m):
    A=(X+1)//z**h
    T=I//z**b
    R=II*incoming//(I*z**h)
    assert I==T*z**b and II*incoming==I*R*z**h
    assert A*z**h==X+1 and A%R==0
    assert D*X-I==incoming*(A//R)*DD
    if h:
        k,r=divmod(b,h)
        assert (T*z**r+incoming*(A//R)*A**k*DD)%X==0
        assert (T+incoming*(A//R)*A**(k+1)*z**(h-r)*DD)%X==0
        assert DD*16*incoming*A**k*T>=z**h
        stats['power steps']+=1
        stats['k=3']+=int(k==3)
        stats['nonzero remainder']+=int(r>0)
    else:
        stats['empty steps']+=1
        T=R=1
    assert (II**15*(nextX+1)**8)**167 <= (I**15*(X+1)**8)**276*(T**8*R**23*(16*m)**30)**167
    assert II**15*(nextX+1)**8<=(I**15*(X+1)**8)**2*(4*m)**15

def forest(p,e):
    X={0:p**e}
    parent={}
    h={}
    def explore(v):
        f=factorint(X[v]+1)
        if v: h[v]=f.get(p,0)
        for q,k in f.items():
            if k==1 and q not in (2,p) and q not in X:
                parent[q]=v
                X[q]=q
                explore(q)
    explore(0)
    rows=set()
    for v,u in h.items():
        if u:
            while v:
                rows.add(v)
                v=parent[v]
    b=e-sum(h.values())
    if not rows or b<=0: return
    I=p**b
    L,rem=divmod(prod(X[v]+1 for v in rows|{0}),prod(rows)*p**(e-b))
    assert not rem
    if not I<L<2*I: return
    order=sorted(rows)+[0]
    stats['partial forests']+=1
    for v,w in zip(order,order[1:]):
        II=I*p**h[v]
        LL,rem=divmod(L*v*p**h[v],v+1)
        assert not rem and II<LL<2*II
        test(v,1,X[w],I,II,L-I,LL-II,p,b,h[v],len(order))
        b+=h[v]
        I,L=II,LL
    assert I==p**e and L==I+1

for p in primerange(3,25):
    for e in range(3,100):
        if (p**e).bit_length()<=102: forest(p,e)

tree=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))
for e in known:
    X={p:p**v for p,v in e.items()}
    edge={}
    for p,t in X.items():
        y=t+1
        for q in e:
            d=1
            while y%q==0:
                y//=q
                d*=q
            if d>1: edge[p,q]=d
        assert y==1
    odd=sorted(set(e)-{2},key=X.get)
    for mask in range(1,1<<len(odd)):
        order=[q for i,q in enumerate(odd) if mask>>i&1]
        S=set(order)
        def cut():
            I=prod(w for (p,q),w in edge.items() if p not in S and q in S)
            L=prod(w for (p,q),w in edge.items() if p in S and q not in S)
            return I,L
        I,L=cut()
        for v,w in zip(order,order[1:]):
            J=prod(y for (p,q),y in edge.items() if p not in S and q==v)
            S.remove(v)
            U=prod(y for (p,q),y in edge.items() if p==v and q in S)
            II,LL=cut()
            z,h=(U,1) if U>1 else (2,0)
            b=0
            while I%z**(b+1)==0: b+=1
            test(X[v],J,X[w],I,II,L-I,LL-II,z,b,h,len(order))
            stats['example steps']+=1
            I,L=II,LL
# Independent congruence controls. Solve A D' = -T z^b mod X.
for z,b,h,A,T in product(range(3,12,2),range(15),range(1,6),[2,4,10],[1,3,7,23,101]):
    X=A*z**h-1
    DD=(-T*z**b*pow(A,-1,X))%X or X
    k,r=divmod(b,h)
    assert DD*16*A**k*T>=z**h
    assert (T*z**r+A**(k+1)*DD)%X==0 and (T+A**(k+2)*z**(h-r)*DD)%X==0
    stats['first' if 2*T*z**r<=X else 'trivial' if 2*T>X else 'second']+=1
print(dict(stats))
