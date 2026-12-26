"""Finite audit of the row inequalities at the low weights."""
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import factorint, isprime
counts=[0,0,0,0]
for w in range(25):
    if not w%2:continue
    for q in ([w,47] if w==9 else [w]):
        for k,t,case in product(range(7),[1,2],range(3)):
            if case and t==2:continue
            if k==0 and q==w:continue  # bounded rows
            if t==2 and q%3==1:continue # would force p=3
            if t==1 and q%3==2:continue # would force p=3
            if t==1 and (case!=1) and q*(-1)**k%4!=1:continue
            if case==2 and q*(-1)**k%8!=1:continue
            if case==0:
                special=(t==2 and k==1 and w==3)
                assert F(w,2**t)**2*F(9,2)**k*(2 if special else 1)>=F(9,4)**2
            else:
                assert w*(25 if case==1 else 5)**k>=25
            counts[case]+=1
for j in range(5,10000,2):
    if j%3==2:
        assert (12*pow(2,j,7)-13)%7==0
        counts[3]+=1
print('odd, twice odd, multiple of four, divisor checks',counts)
for n in [6,60,90,87360,146361946186458562560000]:
    fs=factorint(n)
    assert prod(int(p)**int(e)+1 for p,e in fs.items())==2*n
    a=fs[2]
    S=factorint(2**a+1)
    new=set()
    for p in S:
        for q in factorint(p**fs[p]+1):
            if q>=31 and fs[q]==1 and not (q & (q+1)):
                assert q not in new and q not in S
                new.add(q)
    print(n,a,len(S),sorted(new))

# Necessary Lucas-Lehmer test as in JointPrefix.
def passes(j):
    u=4
    m=(1<<j)-1
    for _ in range(j-2):
        v=u*u
        u=((v&m)+(v>>j)-2)%m
    return u==0

from sympy import primerange
divisors=list(primerange(3,100000))
survivors=[]
for j in primerange(5,8192):
    if j%3!=1:
        continue
    p=12*(1<<j)-13
    if any(p!=r and p%r==0 for r in divisors):
        continue
    if passes(j):
        survivors.append(j)
print("necessary pair sieve through 8191",survivors)
for j in survivors:
    p=12*(1<<j)-13
    print(j,'Euler criterion for base two',pow(2,(p-1)//2,p)==p-1)
assert all(1523%r for r in range(2,40)) and all(127%r for r in range(2,12))
