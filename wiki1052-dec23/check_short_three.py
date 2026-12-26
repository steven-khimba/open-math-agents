"""Integer certificate for the unrestricted parity of the binary exponent."""
from math import gcd,prod
from pathlib import Path
assert __debug__
tested=set()
def trial(x):
    assert x>1
    p=2
    while p*p<=x:
        while x%p==0:
            yield p
            x//=p
        p+=1
    if x>1:yield x

def verify(p,parts):
    assert p>3 and prod(parts)==p-1
    for q in set(parts):
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1 for b in range(2,120))
    tested.add(p)

def step(x,p,v=1):
    assert list(trial(p))==[p] and (x+1)%p**v==0 and (x+1)%p**(v+1)!=0
    tested.add(p)
    return p**v

def root(d,p):
    assert pow(3,2*d,p)==p-1 and pow(3,2*d,p*p)!=p*p-1

# e=2u, 3|u. If the exponent at 73 is at most 8, another row pays 5.
assert step(3**6,73)==73 and 10%5==0
tested.add(5)
for k in range(1,9):
    x=73**k
    if k%2:x=step(step(x,37),19)
    elif k==4:x=step(step(x,14199121),7,2)
    elif k==8:x=step(step(x,113),19)
    assert (x+1)%5==0
root(73,293)
assert step(293,7,2)==49 and 50%5==0 and list(trial(293))==[293]
tested.add(293)
u0=3*73**8*293
known={3,73,293}
for D,path in [
    (10658,[21317,19]),(778034,[1556069]),(438,[1753,877,439]),
    (128334,[1026673,2029]),(128334,[21560113,14747,1229]),
    (128334,[5865890473,769]),(9368382,[599576449]),(2334102,[756249049]),
    (2334102,[65298837553,16300259])]:
    q=path[0]
    assert D%2==0 and u0%(D//2)==0 and (q-1)%(2*D)==0
    verify(q,list(trial(2*D))+list(trial((q-1)//(2*D))) if q-1>2*D else list(trial(2*D)))
    root(D//2,q)
    x=q
    for r in path[1:]:x=step(x,r)
    assert (x+1)%5==0
    known.add(q)

def split_index(d):
    assert d>1 and d%2==1
    factors=[]
    for p in sorted(known):
        count=0
        while d%p==0:
            d//=p
            factors.append(p)
            count+=1
        assert count<=(8 if p==73 else 1)
        if d==1:break
    assert d==1
    return factors

indices=set()
seq=[]
for line in Path('short_three.txt').read_text().splitlines():
    d,h,p=map(int,line.split())
    parts=split_index(d)
    assert 1<=h<=600 and p==4*d*h+1 and p%5==4 and p not in known
    verify(p,list(trial(4*h))+parts)
    root(d,p)
    if p%3==2:
        j=d
        for r in parts:
            if j%r==0 and pow(3,2*(j//r),p)==p-1:j//=r
        assert j>1 and j not in indices and pow(3,2*j,p)==p-1
        assert all(pow(3,2*(j//r),p)!=p-1 for r in set(split_index(j)))
        indices.add(j)
    known.add(p)
    seq.append(p)
assert len(seq)==1200 and len(known)==1212 and max(tested)<2**128
exceptions=[]
for j in indices:
    r=max(split_index(j))
    if r%3==2 and pow(3,2*(j//r),r)==r-1:exceptions.append(j)
assert len(indices)==431 and len(exceptions)==2
print('tested primes',len(tested),'largest',max(tested))
print('forced odd prime factors',len(known),'derived',len(seq))
print('distinct indices',len(indices),'exceptional indices',sorted(exceptions))
print('odd valuations lower bound',1+2*(len(indices)-len(exceptions)))
assert prod(seq[1194:])>2**600
assert 2**1194>2**1193+2389+4*(2**588)**2
print('reserved product bits',prod(seq[1194:]).bit_length())
print('squarefree product bits',prod(known).bit_length())
assert len(tested)==1224
assert Path('short_three_primes.txt').read_text().splitlines()==list(map(str,sorted(tested)))
