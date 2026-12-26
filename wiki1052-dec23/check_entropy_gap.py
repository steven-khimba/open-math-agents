"""Finite controls for EntropyGap. Reuse actual partial forests from check_merge."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import ast
src=Path(__file__).with_name('check_merge.py').read_text()
body=ast.parse(src)
fn=next(s for s in body.body if isinstance(s,ast.FunctionDef) and s.name=='check')
fn.body=fn.body[:next(i for i,s in enumerate(fn.body) if isinstance(s,ast.If))]
fn.body.append(ast.parse("return X,parent,I,marks").body[0])
from sympy import primerange,factorint
exec(compile(ast.Module(body=[fn],type_ignores=[]),'partial','exec'))
stats=Counter()
for p in primerange(3,18):
    for e in range(4,51):
        if (p**e).bit_length()>70: continue
        for mode in range(3):
            X,parent,I,marks=check(p,e,mode)
            for site,h in marks.items():
                if h>e: continue
                q=p**h
                A=T=1
                R=F(0)
                v=site
                prefixes=[(1,F(0))]
                while v:
                    a,rem=divmod(X[v]+1,q)
                    assert rem==0 and a%2==0
                    A*=a
                    R+=F(T,A)
                    T*=I[v]
                    q=v
                    assert T*q==A*(p**h-R)
                    prefixes.append((A,R))
                    v=parent[v]
                C,rem=divmod(X[0]+1,q)
                assert rem==0
                L=C*A
                D=L-T*p**(e-h)
                assert D>0 and T*(X[0]+1)==L*(p**h-R)
                theta=F(D*p**h,T*p**(e-h))
                delta=F(T+D*R,T*p**(e-h))
                assert theta-R==delta>0
                for j,(u,r) in enumerate(prefixes):
                    assert theta-r>=F(1,theta.denominator*u)
                    if j+1<len(prefixes):
                        assert theta-r<=delta+F(2*T,prefixes[j+1][0])
                    stats['prefixes']+=1
                stats['paths']+=1
                stats['partial inputs']+=T>1
                stats['multiple steps']+=len(prefixes)>2
                stats['exact half']+=2*h==e
# Exact integral of F/t^2 between breakpoints of the equality staircase.
for k in range(1,15):
    y=F(1)
    for j in range(k):
        upper=F(1,2**j)
        for i in range(1,257):
            t=upper*F(512-i,512)
            W=y+upper*(1/t-1/upper)
            assert W-upper/t==j
            if i<256: assert 1+W%1==upper/t
            stats['phase']+=1
        y=W
    assert y==1+k
print(dict(stats))
assert stats['multiple steps'] and stats['partial inputs']
