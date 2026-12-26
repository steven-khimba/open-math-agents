"""Finite tests of the exact path and flow steps, separate from abc."""
from fractions import Fraction as Q
from math import gcd, prod, log, isclose
from pathlib import Path
from collections import Counter
import ast
from sympy import primerange

known=ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x,ast.Assign) and x.targets[0].id=='known'))
stats=Counter()

def test_path(xs):
    C=U=1
    V=0
    z=0.
    log_heights=list(map(log,xs))
    for x,y in zip(xs,xs[1:]):
        d=gcd(x+1,y)
        assert d>1 and x%2 and y%2
        u,c=y//d,(x+1)//d
        V=(V+C)*u
        U*=u
        C*=c
        z+=log(log(x)/log(d))+log(log(y)/log(d))
        assert log(c*u) <= 2*(log(x)-log(d))+log(y)-log(d)+1e-10
    assert C*xs[-1]==U*xs[0]+V
    abundance=prod(Q(x+1,x) for x in xs[:-1])
    assert V==U*xs[0]*(abundance-1)
    if abundance<=2:
        assert V*min(xs)<=2*(len(xs)-1)*U*xs[0]
        assert log(C*U)<=z*max(log_heights)+log(2)+1e-10
    assert min(log_heights)>=max(log_heights)*(1-z)-1e-10
    stats['paths']+=1

rows=[p**e for p in primerange(3,60) for e in range(1,7)]
adj={x:[y for y in rows if gcd(x+1,y)>1] for x in rows}
squares={p*p for p in primerange(3,60)}
for x in rows:
    for y in adj[x]:
        for z in adj[y]:
            test_path([x,y,z])
            if {x,y,z}<=squares:
                # The squared roots A²,B²,D² in the field argument.
                A,B,D=x,Q(y*(x+1),y),Q((x+1)*(y+1),y)
                assert A<B<D and B-A==1 and D-B==Q(x+1,y)
                stats['three squares']+=1

for f in known:
    X={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values())==2*prod(X.values())
    H={p:log(x+(p==2)) for p,x in X.items()}
    W={}
    for p,x in X.items():
        for q,y in X.items():
            d=gcd(x+1,y if q!=2 else 2*y)
            if d==1: continue
            w=log(d)
            if q==2:
                w-=log(1+1/x)
                assert w>0
                assert w*log(H[2]/w)<=log(d)*log(log(2*y)/log(d))+log(1+1/x)+1e-10
            W[p,q]=w
    for p,h in H.items():
        assert isclose(sum(w for (i,j),w in W.items() if i==p),h)
        assert isclose(sum(w for (i,j),w in W.items() if j==p),h)
    assert isclose(sum(w*log(H[i]/w) for (i,j),w in W.items()),
                   sum(w*log(H[j]/w) for (i,j),w in W.items()),abs_tol=1e-10)
    stats['balanced solutions']+=1
print(dict(stats))
