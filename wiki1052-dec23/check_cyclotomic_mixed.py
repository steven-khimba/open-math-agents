from math import prod
from sympy import divisors, factorint
if not __debug__: raise RuntimeError
def v(n): return (n&-n).bit_length()-1
def check(p,e):
    C={}
    count=0
    for d in divisors(e):
        C[d],rem=divmod(p**d+1,prod(C[f] for f in C if d%f==0))
        assert not rem
        S=factorint(d)
        if len(S)<2: continue
        k=max(v(p-1),v(p+1))-1+sum(v(q-1) for q in S)
        assert v(C[d]-1)==k,(p,d,k)
        count+=1
    return count
print(sum(check(p,e) for p in range(3,130,2) for e in (945,1155,1575,3003,5005)),'valuation identities')
from math import gcd
pairs=discards=0
for p in range(3,62,2):
    for e in (15,21,33,35,39,45,63,75,105):
        C={}
        bad=0
        for d in divisors(e):
            C[d]=(p**d+1)//prod(C[f] for f in C if d%f==0)
            if len(factorint(d))<2: continue
            if gcd(C[d],d)>1:
                bad+=1
                continue
            k=max(v(p-1),v(p+1))-1+sum(v(q-1) for q in factorint(d))
            if C[d].bit_length()>105: continue
            Q=factorint(C[d])
            assert all((q-1)%(2*d)==0 for q in Q)
            assert any(v(q+1)<=k and ((q+1)>>v(q+1))*(1<<k)>=2*d+2 for q in Q)
            pairs+=1
        assert bad<=sum(factorint(e).values())
        discards+=bad
print(pairs,'retained factors checked by factorisation,',discards,'discards')
adj=removed=0
for p in range(3,80,2):
    for r in (3,5,7,11,13,17,19,23,29,31):
        f=r if (p+1)%r==0 else 1
        b=max(v(p-1),v(p+1))
        prev=None
        for i in range(1,7):
            if r**i>4000: break
            c,rem=divmod(p**(r**i)+1,p**(r**(i-1))+1)
            assert rem==0 and c%f==0 and c//f%r!=0
            c//=f
            if prev is not None:
                K=b+2*v(r-1)-1
                assert v(c-prev)==K
                assert any(x%(1<<(K+1)) not in (1,(1<<(K+1))-1) for x in (prev,c))
                adj+=1
                removed+=int(f>1)
            prev=c
print(adj,'neighbouring layers, including',removed,'with a shared prime removed')
