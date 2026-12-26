"""Partial factorisations of actual Y. No claim these are solutions."""
from math import prod
from itertools import combinations
from sympy import factorint,isprime

def v(x):
    return (x&-x).bit_length()-1

total=odd=multi=cuts=excluded=0
for a in range(5,181):
    Y=2**a+1
    rows=[int(p)**int(e) for p,e in factorint(Y,limit=2000).items()]
    assert prod(rows)==Y
    if max(map(lambda x:v(x+1),rows))>2:
        continue
    choices={}
    for i,x in enumerate(rows):
        for q in factorint(x+1,limit=500):
            q=int(q)
            if q%4==3 and isprime(q) and Y%q:
                choices.setdefault(q,i)
    for f in range(1,len(choices)+1):
        for F in combinations(choices,f):
            k=min(v(q+1) for q in F)
            H=prod((q+1)>>v(q+1) for q in F)
            L=a-sum(v(q+1) for q in F)
            active={choices[q] for q in F}
            h=len(active)
            J=prod(x for i,x in enumerate(rows) if i not in active)
            costs=[v(q+1)+v(rows[choices[q]]+1) for q in F]
            m=min(costs)
            if costs.count(m)!=1 or a<=m or L<k:
                continue
            z=sorted([(rows[i]+1)//prod(-q for q in F if choices[q]==i) for i in active],key=abs)
            P=prod(x-1 for x in z)
            Z=prod(z)
            sign=1 if Z>0 else -1
            assert v(J*P-1)==m
            if any(L==m+v(prod(z[:j])) for j in range(h)):
                excluded+=1
                continue
            total+=1
            odd+=a%2
            multi+=h>1
            d=J*H*abs(Z)-2**L
            assert 0<d*2**k<=J*H*abs(Z)*(f+h+1)
            M=4**h+1+2**h*(f+h+1)
            for j in range(h):
                Zu,Zw=prod(z[:j]),prod(z[j:])
                Pu,Pw=prod(x-1 for x in z[:j]),prod(x-1 for x in z[j:])
                R=H*Zu*(J*P-1)-Pu*sign*2**L
                assert R==H*J*Zu*Pu*(Pw-Zw)-H*Zu+Pu*sign*d
                assert abs(R)>=2**k
                assert abs(R)*min(abs(z[j]),2**k)<=M*J*H*abs(Zu*Z)
                cuts+=1
            D=max(1,2**h-2)
            assert 2**(k*(D+1))<=(M*J*H)**(D+1)*abs(Z)**D
print(total,'selections,',odd,'odd a,',multi,'multiple rows,',cuts,'cuts,',excluded,'valuation coincidences excluded')
assert odd and multi
# Deliberate valuation coincidence with V=5, a=5 and one composite row.
q=83
x=2*q-1
assert x==5*(2**5+1) and isprime(q)
L=5-v(q+1)
z=-2
assert L==v(q+1)+v(z)==v((z-1)-5)
print('one synthetic coincidence detected at a=5, V=5, q=83')
