"""Exact controls for pure successor layers, with synthetic and prime bases."""
from itertools import combinations
from math import prod
from sympy import primerange, isprime

def v(x):
    assert x>0
    return (x & -x).bit_length()-1

indices=[3,5,7,13,17,19,31,61,89,107,127]
rows=prime_rows=single=square=mixed=0
for size in (2,4,6):
    for group in combinations(indices,size):
        p=2*prod(2**t-1 for t in group)-1
        rows+=1
        prime_rows+=int(isprime(p))
        t=group[0]
        assert v(p-1)==t+1
        for l in (3,5,7,11,13,17):
            f=(p**l+1)//(p+1)
            assert v(f-1)==t+v(l-1)
            assert (f-1)>>(t+v(l-1)) & 3 == (-(l-1)>>v(l-1)) & 3
            single+=1
            if rows%13:
                continue
            g=(p**(l*l)+1)//(p**l+1)
            assert v(g-1)==t+v(l-1)
            square+=1
            for m in primerange(3,l):
                x=(p**(l*m)+1)*(p+1)
                y=(p**l+1)*(p**m+1)
                assert x%y==0
                assert v(x//y-1)==t+v(l-1)+v(m-1)
                mixed+=1
control=both=0
for l in primerange(5,1000):
    for t in range(3,201,2):
        k=t+v(l-1)
        if pow(2,k-1,l)!=1:
            continue
        for m in primerange(3,l):
            assert pow(2,k+v(m-1)-1,l)!=1
            control+=1
        both+=1
print(dict(rows=rows,prime_rows=prime_rows,single=single,square=square,mixed=mixed,
           first_order_matches=both,excluded_second_orders=control))

costs=0
for q in primerange(3,500):
    for e in range(1,21):
        z=q**e+1
        H=z>>v(z)
        if q==3:
            assert 4*H>=3**e
        elif e>1 or H>1:
            assert H>=3**e
        costs+=1
print(dict(cost_checks=costs))
