"""Finite local controls, not proofs of the asymptotic statements."""
from ast import Assign, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from sympy import primerange, factorint
known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
c=Counter()
for f in known:
    X={p:p**e for p,e in f.items() if p!=2}
    for p in X:
        if (2**f[2]+1)%p: continue
        d=f[p]&-f[p]
        P=p**d
        stack=[((p,),P,F(1),F(1))]
        while stack:
            path,x,b,s=stack.pop()
            assert P==b*(x+1)-s
            c['paths']+=1
            if b.denominator!=1: c['fractional products']+=1
            for q in X:
                if (x+1)%q: continue
                if q not in path[1:]:
                    assert gcd(b.denominator*s.denominator,q)==1
                    assert (P*s.denominator+s.numerator)%q==0
                    c['residues']+=1
                    if q==p: c['returns']+=1
                if q not in path:
                    bn=b*F(x+1,X[q])
                    stack.append((path+(q,),X[q],bn,s+bn))
for p in primerange(3,125):
    for d in [2,4,8,16]:
        x=P=p**d
        for j in range(1,d.bit_length()+1):
            z,rem=divmod(P+2**j-1,2**j)
            assert rem==0 and z%2==1 and x+1==2*z
            if p>2**j-1: assert gcd(P,2**j-1)==1
            for q in factorint(z,limit=500):
                assert (P+2**j-1)%q==0
            c['affine steps']+=1
            x=z
# Actual short-product collisions for arbitrary shared translates. Use six
# distinct bases, different dyadic exponents, and a common nonzero residue.
for q in primerange(5,80):
    for d in (4,8,16,32):
        L=isqrt(d)
        for residue in {pow(a,d,q) for a in range(1,q)}:
            entries=[]
            for p in primerange(3,20000):
                e=d*2**(len(entries)%3)
                if pow(p,e,q)==residue:
                    entries.append((p,e))
                if len(entries)==6: break
            if len(entries)<6: continue
            assert (L+1)**6>d*(6*L+1)
            table={}
            for u in product(range(L+1),repeat=6):
                z=prod(p**(k*(e//d)) for (p,e),k in zip(entries,u))
                b=z%q
                assert pow(b,d,q)==pow(residue,sum(u),q)
                if b in table:
                    diff=abs(z-table[b])
                    assert diff>0 and diff%q==0
                    assert q**d<=prod(p**(e*L) for p,e in entries)
                    c['collisions']+=1
                    if residue not in (1,q-1): c['nontrivial shifts']+=1
                    break
                table[b]=z
            else: raise AssertionError('missing collision')
print(dict(c))
# Odd ratios recover the dyadic costs for arbitrary small-ratio paths.
for p in (3,5,7,11,13,17,19,23,29,31):
    d=1024
    for a1,a2,c1,c2 in product((1,3,5),repeat=4):
        P=x=p**d
        N,D,A,scale=2,1,1,1
        for a,b in [(a1,c1),(a2,c2)]:
            if gcd(a,b)>1: break
            binary=(x+1)&-(x+1)
            if (x+1)%(binary*a): break
            scale*=binary
            assert scale==N&-N
            x=(x+1)*b//(binary*a)
            D*=b
            A*=a
            N=b*N+scale*A
            assert N<4*d and (P-1)*D+N==scale*A*(x+1)
            c['odd reconstructions']+=1
print('additional odd reconstructions',c['odd reconstructions'])
