"""Small exact checks for both three-factor decompositions."""
from math import gcd,prod
from sympy import factorint
def Y(b):return (1<<b)+1
counts=[0,0,0,0]
for a in range(1,3001):
    odds=[int(p) for p,e in factorint(a).items() if p!=2 for _ in range(e)]
    if len(odds)<2:continue
    p,q=sorted(odds)[:2]
    b=a//(p*q)
    def test(F):
        assert prod(F)==Y(a)
        transfer=[]
        for i in [2,1]:
            overlap=gcd(F[i],prod(F[:i]))
            assert overlap in (1,p,q)
            transfer.append(overlap)
            F[i]//=overlap
        assert all(gcd(F[i],F[j])==1 for i in range(3) for j in range(i))
        return transfer
    usual=test([Y(b),Y(b*q)//Y(b),Y(a)//Y(b*q)])
    counts[0]+=1
    counts[1]+=usual[0]*usual[1]>1
    if p!=q:
        f=Y(b*p)//Y(b)
        other=test([Y(b*q),f,Y(a)//Y(b*q)//f])
        counts[2]+=1
        if Y(b)%q==0:
            counts[3]+=1
            assert prod(other) in (1,p)
assert min(counts)>0
print("nested, overlap, alternate, switched",counts)
