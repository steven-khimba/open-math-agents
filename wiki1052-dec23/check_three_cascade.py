"""Verify forcing from 6 mod 12 using integer arithmetic throughout."""
from math import gcd,prod
from pathlib import Path
assert __debug__
def factors(x):
    p=2
    while p*p<=x:
        while x%p==0:
            yield p
            x//=p
        p+=1
    if x>1:yield x

def certify(p,parts):
    assert prod(parts)==p-1
    for q in set(parts):
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1 for b in range(2,100))
def simple(d,p):
    assert pow(3,d,p)==p-1 and pow(3,d,p*p)!=p*p-1
def initial(d,path):
    q=path[0]
    assert (6*73**31*293)%d==0 and d%4==2
    assert (q-1)%(2*d)==0
    certify(q,list(factors((q-1)//(2*d)))+list(factors(2*d)))
    simple(d,q)
    for x,r in zip(path,path[1:]):
        assert (x+1)%r==0 and (x+1)%(r*r)!=0
        assert list(factors(r))==[r]
    assert (path[-1]+1)%5==0
    return q
seed=[
(10658,[21317,19]),(778034,[1556069]),
(1214819953498,[189511912745689]),(302668452578,[246977457303649]),
(438,[1753,877,439]),(128334,[1026673,2029]),(128334,[21560113,14747,1229]),
(128334,[5865890473,769]),(9368382,[599576449]),(2334102,[756249049]),
(2334102,[65298837553,16300259]),(266045569816062,[7703615519593891273,25939])]
known={3,73,293}
for d,path in seed:
    known.add(initial(d,path))
print('initial',len(known),flush=True)
seq=[]
for p in known:assert list(factors(p))==[p] if p<10**6 else p in {row[1][0] for row in seed}
pool=sorted(known)
for line in Path('three_cascade.txt').read_text().splitlines():
    i,j,k,t=map(int,line.split())
    x,y,z=[pool[l] for l in (i,j,k)]
    assert len({x,y,z})==3 and {x,y,z}<=known and 0<=t<=30
    d=x*y*z*73**t
    p=4*d+1
    assert p not in known and p%5==4
    certify(p,[2,2,x,y,z]+[73]*t)
    simple(2*d,p)
    seq.append(p)
    known.add(p)
    pool=sorted(known)
print('derived',len(seq),'total',len(known),'largest bits',max(known).bit_length())
assert len(seq)==1086 and prod(seq[1080:])>2**550
assert 14*30**5*32*2*2*4 < 10*2**36
assert 2**1080-2*1080-1>4*(2**538)**2
