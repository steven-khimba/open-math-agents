"""Use the NumberDB T62 comparison set, with exact arithmetic."""
from bs4 import BeautifulSoup
from urllib.request import urlopen
from fractions import Fraction
from subprocess import check_output
from math import gcd
import sys
raw=open(sys.argv[1],'rb').read() if len(sys.argv)>1 else urlopen('https://numberdb.org/Abc-triples_of_high_quality').read()
L=[int(x.get_text(strip=True)) for x in BeautifulSoup(raw,'html.parser').select('.table-number')]
assert len(L)%3==0
rows=list(zip(*[iter(L)]*3))
assert all(a+b==c and gcd(a,b)==1 for a,b,c in rows)
code=''.join(f'print(vecprod(factor({a*b*c})[,1]))\n' for a,b,c in rows)
R=list(map(int,check_output(['gp','-fq'],input=code,text=True).split()))
assert len(R)==len(rows)
data=sorted(((Fraction(c**3,r**4),Fraction(c**5,r**6),a,b,c,r) for (a,b,c),r in zip(rows,R)),reverse=True)
print(len(rows),'rows')
for s,t,a,b,c,r in data[:5]:print(a,b,c,r,float(s),float(t)**.2)
print('max sixth-fifths',max(data,key=lambda x:x[1])[2:],float(max(x[1] for x in data))**.2)
print('above',sum(x[0]>5212 for x in data),sum(x[1]>1640**5 for x in data))
for k in range(7):
    W=sorted([(Fraction(a*b*c,r**4)**5*Fraction(c)**k,a,b,c,r) for _,_,a,b,c,r in data],reverse=True)
    print(k,float(W[0][0])**.2,W[0][1:],sum(s>=1303**5*10**(21*k) for s,*_ in W))
for _,_,a,b,c,r in data:
    if a*b*c>=1303*r**4:
        print('product threshold',a,b,c,r,float(Fraction(a*b*c,r**4)))
for k in (1,2,3):
    adjusted=[]
    for _,_,a,b,c,r in data:
        n=a*b*c
        import math
        z=n
        for i in range(k):z//=math.gcd(z,r)
        low=r//math.gcd(r,z)
        adjusted.append((Fraction(n,low*r**4),low,a,b,c,r))
    print('discount',k,max(adjusted),float(max(adjusted)[0]),sum(s>=1303 for s,*_ in adjusted))
assert all(c**5>r**7 for _,_,a,b,c,r in data)
for s in (1,2,3,4):
    print('fullness',s,sum((a*b*c)%r**s==0 for _,_,a,b,c,r in data))
print('quality 1.4 threshold',5212**7)
