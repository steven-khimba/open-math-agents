"""Verify examples and check the parity implication using Pythagorean parameters."""
from math import gcd,isqrt,prod
from itertools import combinations
def factors(n):
    p=2
    while p*p<=n:
        a=0
        while n%p==0:n//=p;a+=1
        if a:yield p,a
        p+=1
    if n>1:yield n,1
def odd(n):return [p for p,a in factors(n) if p!=2 and a%2]
def bit(q,p):
    assert q!=p
    if p==2:return int(q%8 in (3,5))
    return int(pow(q,(p-1)//2,p)==p-1)
def components(O):
    left=set(O)
    while left:
        C={left.pop()}
        while True:
            new={v for v in left if any(bit(v,u) for u in C)}
            if not new:break
            C.update(new);left-=new
        yield sorted(C)
def columns(O,H):
    C=[[2]]+[c for c in components(O) if all(p%4==1 for p in c)]
    return C,[tuple(sum(bit(q,p) for p in c)%2 for c in C) for q in H]
def zero(O,J,first=0):
    C,V=columns(O,J)
    return all(sum(v[i] for v in V)%2==0 for i in range(first,len(C)))
def example(O,H,first):
    assert all(list(factors(p))==[(p,1)] for p in O+H)
    assert sum(p%4==3 for p in O)<=1
    edges=[(p,q) for p,q in combinations([2]+O,2) if bit(q,p)]
    assert len(edges)==len(O) and len(list(components([2]+O)))==1
    assert all(pow(2*prod(O),(q-1)//2,q)==1 for q in H)
    assert all(not zero(O,J,first) for i in range(1,len(H)+1) for J in combinations(H,i))
    print('omit row 2',first,O,H,edges,columns(O,H),'D',2*prod(O)*prod(H)**2)
if __name__=='__main__':
    example([3,61],[5,17],0)
    example([3,13],[29,109],0)
    example([3,37],[13,53],0)
    example([5,11],[17,29],0)
    example([3,13,61],[17,137],1)
    example([3,13,277],[5,17],1)
    assert not zero([3],[5]) and zero([3],[5],1)
    count=[0,0];active=[0,0]
    for r in range(2,340):
        for s in range(1,r):
            if (r-s)%2==0 or gcd(r,s)!=1:continue
            m=r*r-s*s;n=2*r*s;w=r*r+s*s
            if (n&-n).bit_length()%2==0:continue # even valuation required
            O=odd(m*n)
            if sum(p%4==3 for p in O)>1:continue
            J=odd(w)
            assert zero(O,J,int(n%8==4))
            assert (sum(bit(q,2) for q in J)%2)==int(n%8==4)
            count[1]+=1;active[1]+=bool(J)
    for X in range(3,1100,2):
        for Y in range(1,X,2):
            E=X*X-Y*Y
            if gcd(X,Y)>1 or E%16 or (E&-E).bit_length()%2:continue
            O=odd(E)
            if sum(p%4==3 for p in O)>1:continue
            J=odd(X*Y)
            assert zero(O,J)
            count[0]+=1;active[0]+=bool(J)
    print('odd-square and Pythagorean checks',count,'nonempty',active)
