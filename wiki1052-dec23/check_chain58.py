"""Finite checks for the chain identities. These are not asymptotic tests."""
from itertools import product, combinations
from math import prod, log
from sympy import symbols, cyclotomic_poly, resultant, totient, primerange, Poly
if not __debug__:raise RuntimeError('Enable assertions')
t=symbols('t')
polys=res=sets=0
for ds in product(range(2,6),repeat=2):
    rows=[t]
    for d in reversed(ds): rows.insert(0,d*rows[0]-1)
    forms=[]
    for i,x in enumerate(rows):
        for f in range(1,5-i):
            poly=Poly(cyclotomic_poly(2*f,t).subs(t,x),t)
            assert Poly(x**f+1,t).rem(poly).is_zero
            forms.append((f,poly))
            polys+=1
    bad=prod(ds)
    for (_,u),(_,v) in combinations(forms,2):
        r=int(resultant(u.as_expr(),v.as_expr(),t))
        assert r
        bad*=abs(r)
        res+=1
    for p in primerange(11,100):
        if bad%p==0:continue
        actual=set()
        for f,u in forms:
            roots={a for a in range(p) if int(u.eval(a))%p==0}
            assert len(roots)==(int(totient(2*f)) if (p-1)%(2*f)==0 else 0)
            assert not actual.intersection(roots)
            actual.update(roots)
        sets+=1
print(polys,'cyclotomic divisibilities',res,'nonzero resultants',sets,'disjoint residue systems')
for h in (100,1000,10000):
    total=sum(max(0,int((h-i*log(3))/log(2))) for i in range(h+1))
    main=h*h/(2*log(2)*log(3))
    assert abs(total-main)<3*h
    print(h,total,round(main,2))
