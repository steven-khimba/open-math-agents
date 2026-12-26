"""Finite tests of the progressions, binary factors and companion path deletion."""
from math import gcd,lcm,isqrt,prod
from fractions import Fraction
from sympy import factorint, n_order, primerange, isprime
def test(t,h,p):
    if not isprime(p):return
    order=int(n_order(2,p))
    if order%2:return
    if not h:
        assert t==2
        return
    d=order//2
    m=d//(d&-d)
    assert d&-d<=2**h
    assert (t-1)%(n_order(2,m) if m!=1 else 1)==0
    D=lcm(*(q-1 for q in primerange(3,h//2+1) if n_order(2,q)==q-1))
    assert (t-1)%D==0
    J=isqrt((d-1)//h)+1
    r,j=min((abs((j*(t+h)+d)%(2*d)-d),j) for j in range(1,J+1))
    assert r*J<=2*d and p.bit_length()<=j*(h+1)+r+1
count=0
for t in primerange(2,64):
    x=2**t-1
    if not isprime(x):continue
    seen=set()
    for h in range(t):
        if x>=2**64:break
        f=factorint(x)
        if len(f)!=1:break
        p=next(iter(f))
        if p in seen:break
        seen.add(p)
        test(t,h,x)
        if x!=p:assert x in (25,121,32761)
        count+=1
        x=2*x-1
print('chain prefixes',count)
for n in [6,60,90,87360,146361946186458562560000]:
    f=factorint(n)
    odds={p**e:p for p,e in f.items() if p!=2}
    starts={x for x in odds if (x+1)//2 not in odds}
    ends={}
    for x in starts:
        y=x
        while 2*y-1 in odds:y=2*y-1
        ends[x]=y
    active={x for x in starts if not isprime((x+1)//2) and (x+1)&x}
    kept=starts-active
    for x in active:
        while 2*odds[ends[x]]-1 in kept:
            x=2*odds[ends[x]]-1
            kept.remove(x)
    ratio=prod(Fraction((x+1)*((ends[x]-1)//(x-1)),ends[x]) for x in kept)
    assert ratio<Fraction(1993,1000)
    print(n,sorted(active),ratio)
