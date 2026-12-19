"""Audit coverage and recompute a sample with independent trace recurrence."""
from math import isqrt, comb
import csv

def load(file,lo,hi,cap):
    with open(file) as f:
        rows=list(csv.DictReader(f))
    assert [int(r['j']) for r in rows]==[j for j in range(lo,hi+1,2) if j%7 and j%15]
    for r in rows:
        j=int(r['j'])
        assert r['group']==('seed' if j==1 else 'control' if any(j%p==0 for p in range(2,isqrt(j)+1)) else 'prime')
        b=int(r['first_b_or_zero'])
        assert int(r['cap'])==cap and (b==0 or 2<=b<=cap)
        assert not b or all(b%(p*p) for p in range(2,isqrt(b)+1))
        assert abs(int(r['side']))==int(bool(b))
        yield j,(b,r['group'],int(r['side']),int(r['bits']))

def report(rows,lo,hi,cap):
    groups=[[b for j,(b,g,_,_) in rows.items() if lo<=j<=hi and g==group] for group in ('prime','control')]
    a,c=[sum(b==0 or b>cap for b in group) for group in groups]
    m,n=map(len,groups)
    # One-sided Fisher exact comparison, descriptive only for this deterministic sequence.
    p=sum(comb(m,k)*comb(n,a+c-k) for k in range(a,min(m,a+c)+1))/comb(m+n,a+c)
    print(f'{lo}-{hi} b<={cap} prime {a}/{m} composite {c}/{n} upper tail {p:.5f}')

def audit(rows):
    x,y=5,235
    samples=0
    for i in range(1,23*max(rows)+1,2):
        j=i//23
        if i%23==0 and j in rows:
            b,g,side,bits=rows[j]
            assert x.bit_length()==bits
            if (j<=401 and b) or (j>401 and j%53==0 and b):
                v=isqrt((x*x-3)//b**3)**2*b**3
                assert (x-2)**2<v<x*x-2 and (v-(x-1)**2)*side>0
                samples+=1
        x,y=y,48*y-x
    print('Witness cross-checks',samples)

if __name__=='__main__':
    rows=dict(load('dec19-prime.csv',1,1001,10000))
    assert [j for j,(b,*_) in rows.items() if 23<j<=401 and not b]==[211,239,241,337,349,367,377]
    rows.update(load('dec19-prime-extended.csv',1003,3001,100))
    for lo,hi in [(25,401),(403,1001),(1003,3001),(403,3001)]:
        for cap in ([10,100,10000] if hi<=1001 else [10,100]):
            report(rows,lo,hi,cap)
    deep=dict(load('dec19-prime-deep.csv',1003,1501,10000))
    for j,(b,g,side,bits) in deep.items():
        assert rows[j]==(b,g,side,bits) if b<=100 else rows[j]==(0,g,0,bits)
    rows.update(deep)
    report(rows,1003,1501,10000)
    report(rows,403,1501,10000)
    audit(rows)
