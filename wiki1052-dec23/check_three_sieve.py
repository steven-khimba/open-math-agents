"""Check each path independently, including primality and exact valuations."""
from pathlib import Path
from math import gcd,prod,lcm
from fractions import Fraction as F
from functools import lru_cache
from sympy import factorint
assert __debug__
@lru_cache(None)
def prime(p):
    if p==2:return True
    assert p>2 and p%2
    f=factorint(p-1)
    assert prod(q**v for q,v in f.items())==p-1
    for q in f:
        assert prime(q)
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1 for b in range(2,500))
    return True

def payment(x,q):
    assert prime(q) and q>3 and (x+1)%q==0
    z=x+1
    while z%q==0:z//=q
    return (x+1)//z

def check(d,paths):
    ends=[]
    excepts=set()
    for path in paths:
        x=3**d
        for q in path[:-1]:
            x=payment(x,q)
        if len(path)>1:excepts.add(path[0])
        q=path[-1]
        z=payment(x,q)
        ends.append((q,x))
    if len(paths)==1:assert q in (5,7) and z>q
    else:
        assert len(paths)==2 and ends[0][0]==ends[1][0]
        assert ends[0][1]!=ends[1][1]
    return excepts

def density(ts):
    if 1 in ts:return F(1)
    small=[t for t in ts if t<=7 or t in (9,15,21,25)]
    large=[t for t in ts if t not in small]
    assert all(prime(t) for t in large)
    period=lcm(*small)
    safe=sum(not any(i%t==0 for t in small) for i in range(period))
    return 1-F(safe,period)*prod(1-F(1,t) for t in large)

groups={}
for line in Path('three_paths.txt').read_text().splitlines():
    d,*parts=line.split()
    d=int(d)
    s=(d&-d).bit_length()-1
    g=groups.setdefault(s,{})
    t=d>>s
    assert t not in g
    g[t]=check(d,[list(map(int,p.split(','))) for p in parts])
total=F(0)
for s,g in sorted(groups.items()):
    ts=[t for t in g if not any(t!=v and t%v==0 for v in g)]
    err=F(0)
    for t in ts:
        d=t<<s
        allowance=sum(F(1,t*q) for q in g[t])
        if d in (6,8):
            q={6:73,8:193}[d]
            assert g[t]=={q} and payment(3**d,q)==q
            if d==6:assert payment(q*q,5)>=5 and payment(3**d,5)==5
            else:assert payment(q*q,5)>5
            if d==6:
                # k=1+v_73(e). Every k<32 forces another 5 or a repeated 7.
                for k in range(1,32):
                    x=73**k
                    if k%2:
                        assert payment(x,37)==37 and payment(37,19)==19 and payment(19,5)==5
                    elif k%4:
                        assert payment(x,5)>=5
                    elif k%8:
                        assert payment(x,14199121)==14199121 and payment(14199121,7)>7
                    elif k%16:
                        assert payment(x,113)==113 and payment(113,19)==19 and payment(19,5)==5
                    else:
                        r=325188939908904785521061417281
                        assert payment(x,r)==r and payment(r,7)==7
                        assert payment(r,1110085633)==1110085633 and payment(1110085633,7)==7
                assert payment(3**438,293)==293 and payment(293,7)>7
                allowance=F(1,t*73**31*293)
            else:
                assert payment(193**3,97)==97 and payment(97,7)>7
                allowance=F(1,t*193**3)
        if d==9:
            assert g[t]=={37} and payment(3**333,223)==223
            assert payment(223,7)==7 and payment(3**9,7)==7
            allowance=F(1,t*37*223)
        err+=allowance
    value=density(ts)-err
    print(s,len(g),'minimal',len(ts),'conditional ppm floor',int(value*10**6))
    total+=value/2**(s+1)
print('exclusion ppm floor',int(total*10**6))

assert total>F(638,1000)
