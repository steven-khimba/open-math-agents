"""Finite tests of the all-supplier lower bound. Run with assertions enabled."""
from sympy import factorint, primerange
from math import prod
from functools import lru_cache

@lru_cache(None)
def fac(n):
    return factorint(n)

def bad(q):
    return q>2 and q%3==2

def M(n):
    return sum(e for q,e in fac(n).items() if bad(q))

def row(p,e):
    x=p**(e&-e)
    u=e//(e&-e)
    paid=x**u+1
    extra=sum(v for r,v in fac(u).items() if bad(r) and paid%r==0
              and not (x%3==2 and (x+1)%r==0))
    bound=M(x+1)+(x%3==2)*M(u)+2*extra
    assert M(paid)>=bound and (M(paid)-bound)%2==0
    return bound,extra

assert __debug__
pairs=lifts=0
for p in primerange(3,150):
    for e in range(1,1+100//p.bit_length()):
        pairs+=1
        lifts+=row(p,e)[1]
for p,e in [(3,55),(7,55),(19,25),(29,25)]:
    if (p**e+1).bit_length()<130:
        pairs+=1
        lifts+=row(p,e)[1]
assert lifts
print('row tests',pairs,'lift units',lifts)
for n in (6,60,90,87360,146361946186458562560000):
    f=fac(n)
    assert prod(p**e+1 for p,e in f.items())==2*n
    a=f[2]
    Y=2**a+1
    W=n//(2**a*Y*prod(q for q in f if q>3 and Y%q))
    F=sum(v%2 for q,v in fac(Y).items() if bad(q))
    G=sum(e-max(1,fac(Y).get(q,0)) for q,e in f.items() if q%3==1)
    E=sum(fac(p**e+1).get(3,0)-1 for p,e in f.items() if p>2 and (p**e+1)%3==0)
    B=sum(M(p**e+1) for p,e in f.items() if p>2)
    L=sum(row(p,e)[0] for p,e in f.items() if p>2)
    assert 9*W>=5*3**(F+B+E)*7**G and B>=L
    print(n,'W F B E G lower-B',W,F,B,E,G,L)
