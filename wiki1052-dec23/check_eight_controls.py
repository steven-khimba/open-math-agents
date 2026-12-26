"""Small checks against both graph transcripts and path accounting."""
from pathlib import Path
import math
import re
if not __debug__: raise RuntimeError("Enable assertions")
def read(name):return Path(__file__).with_name(name).read_text().splitlines()
forward=read('one_five.log')
backward=read('replay_one_five.log')
L=0
w=1
both={}
order=[]
for line in backward:
    x=line.split()
    if x[0]=='p':
        p,r,s,n,e,c=map(int,[x[1],x[2],x[3],x[5],x[7],x[9]])
        order.append(p)
        L+=w*(r+s)+2*(w-1)
        both[p]=[n,e]
    elif x[0]=='mixed':
        assert p==41
        L+=int(x[2])*(1+int(x[6]))
    elif x[0]=='width':
        w=int(x[1])
        both[p].append(w)
        assert int(x[7])==L
        if p!=41:assert int(x[5])==0
        else:assert int(x[5])==3
assert order==[7,11,13,17,19,23,31,29,37,41,43] and L==132416
assert both[43]==[0,0,0]
mixed=[]
for line in forward:
    x=line.split()
    if x[0]=='compression':
        assert both[29]==[int(x[j]) for j in (2,4,6)]
    elif x[0]=='prime':p=int(x[1])
    elif x[0]=='rounds':n=int(x[5])
    elif x[0]=='paths':assert both[p]==[n,int(x[1]),int(x[3])]
    elif x[:2]==['isolated','mixed']:
        d,q,r=map(int,x[2:7:2])
        word=list(map(int,x[7]))
        assert len(word)==d and 5 in word and set(word)<={1,5}
        for seed in range(1,q):
            y=seed
            for t in word*r:
                y=(2**t*y-1)%q
                if y==0:break
            else:raise AssertionError((seed,q))
        mixed.append((d,q,r))
assert sorted(mixed)==[(22,47,6),(62,43,2),(100,47,1)]
print("Both graph transcripts agree on final junction and arc counts")
print("Every starting residue excluded on all three mixed cycles")
print("Total letter allowance",L)
excluded=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,127,8191]
assert all(all(p%i for i in range(2,math.isqrt(p)+1)) for p in excluded)
assert all(2**t-1 in (3,7,31,127) or any((2**t-1)%q==0 and
    (2**t-1)%r==0 for q in excluded for r in excluded if q!=r)
    for t in range(2,9))
assert L+24935+3==157354
K=1+34+35*157354
assert 8*60*(K+1)<2**33
print("Nonunit step bound for one path with arbitrary odd anchor",K)
assert '82415' in read('eight_prefix.log')[-1] and '82415' in read('replay_eight_prefix.log')[-1]
# Confirm the finite lifting bound in the old small-base argument remains valid.
assert 8*(143+61)<2**64
for s,t in ((0,0),(1,0),(0,9)):
    k=2*(s+t//9+4)
    assert t+8*(157354*(k+34)+34+k)<=3000000*(s+t+30)
theta=0.3739558136192/math.log(2)
print("Numerical coefficients",theta/(1+theta),1/(2*math.log2(2+1/theta)),1/math.log2(1+1/theta))

# All 255 nonempty subsets of allowable steps on each known example.
from fractions import Fraction
from math import prod,gcd
from itertools import product
def factor(n):
    x=2
    while n>1:
        if x*x>n:
            yield n,n
            break
        w=1
        while n%x==0:
            w*=x
            n//=x
        if w>1:yield x,w
        x+=1
def v2(x):return (x&-x).bit_length()-1
covers=prefixes=0
for num in (6,60,90,87360,146361946186458562560000):
    X=dict(factor(num))
    assert prod(x+1 for x in X.values())==2*num
    odd=set(X)-{2}
    pay={p:{q:gcd(X[q],x+1) for q in odd if gcd(X[q],x+1)>1} for p,x in X.items()}
    multi={q for q in odd if sum(q in pay[p] for p in X)>1}
    S=sum(bool(set(pay[p])&multi) for p in odd)
    t={p:v2(X[p]+1) for p in odd}
    for mask in range(1,256):
        up={}
        for p in odd:
            for q in odd:
                if mask>>(t[p]-1)&1 and X[p]+1==X[q]<<t[p]:
                    assert q not in up
                    up[q]=p
        paths=[]
        for q in set(X)-set(up.values()):
            row=[X[q]]
            while q in up:
                q=up[q]
                row.append(X[q])
            paths.append(row)
        assert sorted(sum(paths,[]))==sorted(X.values())
        if mask==255:assert len(paths)-1<=2*(S+sum(j>=9 for j in t.values())+4)
        top=1
        A=Fraction(1)
        for row in sorted(paths):
            assert Fraction(1,2*top)<=1-A/2<=Fraction(3*len(paths),row[0])
            A*=prod(Fraction(x+1,x) for x in row)
            top*=row[-1]
            assert top%A.denominator==0
            prefixes+=1
        assert A==2
        covers+=1
    D0=1
    starts=[]
    seen=set()
    for q,r in pay[2].items():
        if q in multi:
            D0*=r
            continue
        assert X[q]==r
        while True:
            assert q not in seen
            seen.add(q)
            if t[q]>8:starts.append(X[q]);break
            y=(X[q]+1)>>t[q]
            if y not in X.values() or y==X[2]:starts.append(y);break
            q=next(p for p in odd if X[p]==y)
    assert max(map(starts.count,starts),default=0)<=8
    print("n",num,"D0",D0,"anchors",sorted(starts))
print("abundance prefix checks",prefixes,"path covers",covers)
