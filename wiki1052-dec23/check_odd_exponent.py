"""Exact lifting for three fixed representatives, no primality oracle."""
def valuation(n):
    assert n
    return (n & -n).bit_length()-1

def lift(x,N):
    assert x%8==3
    M=1<<(N+2)
    a=1
    y=x%M
    step=x*x%M
    candidates=[]
    for j in range(2,N+1):
        assert valuation(step-1)==j+1
        if (y+x+2)%(1<<(j+2)):
            y=y*step%M
            a+=1<<(j-1)
        assert 0<a<1<<j and (y+x+2)%(1<<(j+2))==0
        if j%2 and a.bit_length()==(j+1)//2:
            candidates.append((j,a))
        step=step*step%M
    assert pow(x,a,M)==y
    return candidates

for x in (3,11,-13):
    print(x,lift(x,8191))

# Check the exceptional index and the exact difference for odd substitutions.
assert valuation((3**11+5)//4)==8
assert 3**9+1==4*7*19*37
checked=0
for p in range(3,256,4):
    b=valuation(p+1)
    for l in range(3,64,4):
        F=(p**l+1)//(p+1)
        assert valuation(F-l)==b
        for m in (3,7,11,15):
            G=(p**(l*m)+1)//(p**m+1)
            assert valuation(F-G)==b+1
            checked+=1
print('difference checks',checked)
