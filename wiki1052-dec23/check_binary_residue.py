"""Enumerate the two possible signs and every subset modulo 2^K."""
from math import isqrt

K=4096
def lucas_lehmer(p):
    if p==2:
        return True
    m=(1<<p)-1
    s=4
    for _ in range(p-2):
        x=s*s
        s=((x&m)+(x>>p)-2)%m
    return s==0

indices=[p for p in range(2,K) if all(p%d for d in range(2,isqrt(p)+1)) and lucas_lehmer(p)]
print('indices',indices)
mod=1<<K
res=[1]
for t in indices:
    inv=pow((1<<t)-1,-1,mod)
    res += [(x*inv)%mod for x in res]
assert len(res)==len(set(res))==2**len(indices)
minimum,mask=min((min(x,mod-x),i) for i,x in enumerate(res) if i)
selected=[t for i,t in enumerate(indices) if mask>>i&1]
test=minimum
for t in selected:
    test=test*((1<<t)-1)%mod
assert test in [1,mod-1]
print(len(res)-1,'nonempty subsets, minimum at',selected)
print('minimum bit length',minimum.bit_length())
assert minimum==((1<<2203)+1)//3
for k in [16,32,64,128,256,512,1024,2048,4096]:
    m=1<<k
    count=1<<sum(t<k for t in indices)
    least=min(min(y,m-y) for y in (x%m for x in res[1:count]))
    print(k,least.bit_length())
    assert least>=2**(k//2-2)
