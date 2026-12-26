"""Finite local controls for SecondDeficiency and GlobalCount."""
from math import gcd,prod,comb
from itertools import product
from sympy import primerange,factorint,divisors,totient
from fractions import Fraction
def strip(n):
    for p in (2,3):
        while n%p==0:
            n//=p
    return n

# Test the exact second numerator including all signs of the main term.
signs=[0]*3
zero=0
for p in primerange(5,150):
    for P in range(1,33,2):
        if P%3==0:continue
        for k in range(1,22):
            q0=2*k*p+1
            for A in range(1,41):
                K=P*q0-A
                if K<=0 or K%4 or gcd(A,P)>1:continue
                for j in set([1,2,P*k//A,P*k//A+1]):
                    if not j:continue
                    q1=2*j*p+1
                    N=A*j-P*k
                    H=P*q0*q1-K*(q1+1)
                    assert H==2*p*N+2*A-P
                    signs[(N>0)-(N<0)+1]+=1
                    if N==0:
                        assert j%P==0 and k==j//P*A
                        assert K==P+A*(q1-2)
                        if q1%8==3:
                            assert q0%8==7
                            zero+=1
print('Negative, zero, positive N identities',signs,'mod 8 contradictions',zero)
checks=0
for p in primerange(5,220):
    for base in (2,3):
        entries=[]
        for h in range(1,60):
            u=pow(base,-h,p)
            if u%base:entries.append((h,u,2*u*base**h-1))
        for (h,u,q),(H,U,Q) in zip(entries,entries[1:]):
            assert U*base**(H-h)>=p+u
            assert u*(Q+1)>=(p+u)*(q+1)
            checks+=1
print('Geometric spacing checks',checks)
# Deterministic reconstruction, with different sets of small primes.
for n in [6,60,90,87360,146361946186458562560000]:
    fs=factorint(n)
    assert prod(p**f+1 for p,f in fs.items())==2*n
    for y in (2,3,7,17,100):
        header={p:f for p,f in fs.items() if p<=y}
        def traverse(reader):
            result=header.copy()
            queue=list(sorted(result))
            seen=set(queue)
            for p in queue:
                if p not in result:result[p]=reader(p)
                for q in sorted(factorint(p**result[p]+1)):
                    if q not in seen:
                        seen.add(q)
                        queue.append(q)
            return result
        data=[]
        def encode(p):
            data.extend([1]*(fs[p]-1)+[0])
            return fs[p]
        assert traverse(encode)==fs
        data.extend([1,0])
        stream=iter(data)
        def decode(p):
            j=1
            while next(stream):j+=1
            return j
        assert traverse(decode)==fs and list(stream)==[1,0]
print('Header and padded-stream reconstruction checks',25)
roots=0
for F in range(1,90,2):
    for r in primerange(3,250):
        rho=sum(x*(pow(x,F,r)+1)%r==0 for x in range(r))
        assert rho==1+gcd(F,r-1)==1+sum(totient(d) for d in divisors(F) if (r-1)%d==0)
        roots+=1
print('Sieve root counts',roots)
for F in [1,3,5,9,15]:
    for j in [0,2,4,6]:
        for x in range(1,500):
            k=sum(x*(pow(x,F,r)+1)%r==0 for r in primerange(5,50))
            assert sum((-1)**i*comb(k,i) for i in range(j+1))>=int(k==0)
print('Bonferroni upper bounds',5*4*499)
# Check the binary elimination identities on integer progressions, without
# requiring primality. The variable U can have a nontrivial denominator.
def val(n,r):
    a=0
    while n%r==0:
        n//=r
        a+=1
    return a
cases=den=0
for p in primerange(5,200):
    for j in range(1,21):
        h=val(j*p+1,3)
        u=(j*p+1)//3**h
        for t in range(1,16):
            d=val(u+t*p,3)
            v=(u+t*p)//3**d
            U=Fraction(v*3**d,3**h)
            c=(u*u-U)/p
            assert c==j*U-t*u
            assert j*u-t==c*3**h
            assert j*j*U==t*c*3**h+j*c+t*t
            B=17
            C=4*Fraction(B,u)**2*c*Fraction(v,t)**3
            assert C*3**(3*d)/(2*p*B)**2==(1-U/(u*u))*(1+Fraction(u,p*t))**3
            cases+=1
            den+=int(U.denominator!=1)
print('Binary identities and non-integral U cases',cases,den)
tests=0
for b in range(3,12000,8):
    w=min(val(3**b+5,2)-2,18)
    for t in range(3,w+1):
        m=1<<(t-1)
        r=(-pow(b,-1,m))%m
        for j in (r,r+m):
            assert (3*pow(5,j,4*m)+1)%(4*m)==0
            tests+=1
print('Ternary valuation transfers',tests)
