"""Small-field incidence checks and exact full-sized parameter checks."""
from itertools import product
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions")
for q in (3,5,7):
    points=list(product(range(q),repeat=3))
    def graph(t):
        return {(a,b,c,t*(a*b+c*c)%q) for a,b,c in points}
    base=graph(1)
    count=0
    for t in range(1,q):
        other=graph(t)
        for i,j,k,h in product(range(q),repeat=4):
            if t==1 and i==j==k==h==0:
                continue
            common=sum(((a+i)%q,(b+j)%q,(c+k)%q,(d+h)%q) in base for a,b,c,d in other)
            if t==1:
                assert common==(q*q if i or j or k else 0)
            else:
                assert q*q-q<=common<=q*q+q
            count+=1
    print(q,"translate comparisons",count)
for j in range(5,105):
    q=3**j
    heights=Q(1,q**4),Q(1,(3*q)**4)
    for H,Hnext,d,incoming,common in [
            (heights[0],heights[0],q**3,81*q**3,q**2),
            (heights[0],heights[1],81*q**3,(3*q)**3,q**2+q)]:
        b=H/d
        G=common*b
        assert q**3*b==Hnext
        assert G**3<=108*Hnext**3/incoming
        assert (q*q-q)*b>2*Hnext/incoming
    assert (q**3//(j*j))*Q(1,q**3)<=Q(1,j*j)
print("100 block sizes passed")
