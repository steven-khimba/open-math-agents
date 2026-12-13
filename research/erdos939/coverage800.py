"""Cross-check coefficient coverage. This does not certify individual elliptic exclusions."""
from math import gcd,isqrt
from itertools import product
from functools import lru_cache
from pathlib import Path
from ast import literal_eval
from excess import patterns
primes=[q for q in range(3,801,2) if all(q%i for i in range(2,isqrt(q)+1))]
@lru_cache(None)
def terms(p,a):
    return {a*pow(x,4,p)%p for x in range(1,p)}
def viable(a,b,c):
    if (b+c)%16:return False
    for p in primes:
        if p>41 and (a*b*c)%p:continue
        X,Y,Z=[terms(p,v%p) for v in (a,b,-c)]
        if (a*b*c)%p==0:
            if not any((x+y)%p in Z for x in X for y in Y):return False
        elif not any((x+y)%p in Z|{0} and (x or y) for x in X|{0} for y in Y|{0}):return False
    return True
def divisors(n):return [k for k in range(1,n+1) if n%k==0]
def independent():
    for d in range(13,801):
        if not any(d%p==0 for p in primes if p>11):continue
        if any(d%j**4==0 for j in range(2,6)):continue
        for a in divisors(d):
            for b in divisors(d//a):
                c=d//a//b
                if b*c%2==0 or gcd(a,b*c)>1 or gcd(b,c)>1:continue
                for x,y in product([b,-b],[c,-c]):
                    if x<=y and x<0 and viable(a,x,y):yield d,(a,x,y)
def logged(file):
    for line in Path(file).read_text().splitlines():
        if line.startswith(('verdict ','result ')):
            _,d,s=line.split(' ',2)
            t,r=s.rsplit(' ',1)
            yield (int(d),literal_eval(t)),r
local=list(patterns(800))
assert sorted(independent())==sorted(local)
rank=[(int(l.split()[0]),literal_eval(l.split(' ',1)[1])) for l in open('excess.log')
      if l[0].isdigit() and int(l.split()[0])<=800]
print('local',len(local),'rank survivors',len(rank))
for lo,hi,file in [(1,123,'beyond'),(124,200,'beyond200'),(201,256,'beyond256'),(257,257,None),
                   (258,400,'interval400'),(401,512,'replay512'),(513,600,'replay600'),(601,700,'interval700'),(701,800,'replay800')]:
    here=[v for v in local if lo<=v[0]<=hi]
    after=[v for v in rank if lo<=v[0]<=hi]
    if not file:
        assert here==after and len(here)==3
        continue
    lines=Path(file+'.log').read_text().splitlines()
    rows=list(logged(file+'.log'))
    assert lines[-1].startswith(('coverage ','unresolved '))
    if lines[0].startswith('local '):
        assert len(here)==int(lines[0].split()[1])
    else:assert [v for v,r in rows]==here
    assert [v for v,r in rows if r!='rank']==after
    missing=[v for v,r in rows if r in ['None','False']]
    assert missing==literal_eval(lines[-1].split('unresolved ')[1])
    print(lo,hi,len(here),len(after),'separate checks',missing)
