"""Small exact checks of order and spacing. No assumption of perfection."""
from math import gcd,lcm,isqrt
from itertools import combinations
from sympy import isprime,n_order
def collision(n,r,s,j,D):
    assert (s*pow(2,j,n)-r)%n==0
    assert pow(2,D,n)==1
    L=isqrt(D)
    terms=[(1<<u)*r**v*s**(L-v) for u in range(L+1) for v in range(L+1)]
    assert len(set(terms))==len(terms)>D
    assert len({x%n for x in terms})<=D
    assert n<max(terms)
n1=n2=n3=deg=0
for U in range(2,33,2):
    for B in (1,3,5,7):
        A=U*B
        c=gcd(A,U+2)
        entries=[]
        for j in range(2,25):
            p=A*2**j-U-1
            if not isprime(p): continue
            d=int(n_order(2,p))
            if d%2:continue
            entries.append((j,d))
            if d<1000:
                collision(p,U+1,A,j,d)
                n1+=1
            if (U,B)==(12,1):
                assert j*j<=25*d
        for (i,d),(j,e) in combinations(entries,2):
            g=gcd(d,e)
            if 2**i<=U+2: continue
            odd=g//(g&-g)
            assert g//odd<=U+2
            z=odd//gcd(odd,c)
            assert d*e==lcm(d,e)*g
            assert pow(2,j-i,z)==1%z
            assert z<2**(j-i)
            n2+=1
            if z<=1:continue
            if U+2==A*2 or A%(U+2)==0 and (A//(U+2)).bit_count()==1:
                deg+=1
                continue
            collision(z,(U+2)//c,A//c,i,j-i)
            n3+=1
print(dict(first_collisions=n1,gcd_tests=n2,second_collisions=n3,degenerate=deg))
from fractions import Fraction as F
for k in range(10):
    for t in (1,2):
        w=81 if k==0 else (25 if t==1 else 9) if k==1 else (3 if t==2 else 1)
        assert F(w,2**t)*F(9,2)**k>=F(81,8)
        if t==1:assert F(w,2)*9**k>=F(81,2)
print('row comparisons',20)
