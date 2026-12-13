"""Binary residue matrices for odd 2-adic valuation. No symmetry assumed."""
from itertools import combinations,product
from math import isqrt,prod
def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def bit(a,p):
    x=pow(a,(p-1)//2,p)
    assert x in (1,p-1)
    return int(x!=1)
def qbit(a,p):
    x=pow(a,(p-1)//4,p)
    assert x in (1,p-1)
    return int(x!=1)
def rank(rows):
    basis={}
    for row in rows:
        a=sum(x<<i for i,x in enumerate(row))
        while a:
            j=a.bit_length()-1
            if j not in basis:basis[j]=a;break
            a^=basis[j]
    return len(basis)
def matrices(O,H):
    assert len(set(O+H))==len(O+H) and all(p>2 and prime(p) for p in O+H)
    P=[p for p in O if p%8==5 and all(not bit(q,p) for q in O if q!=p)]
    R=[q for q in O if q not in P]
    A=[[qbit(q,p)^int(q%4==3) for q in R]+[bit(q,p) for q in H] for p in P]
    A.append([bit(2,q) for q in R]+[0]*len(H))
    def L(p,q):
        if p!=q:return bit(q,p)
        return sum(bit(x,p) for x in O if x!=p)%2
    W=[p for p in O if p%4==1]
    M=[p for p in O if not bit(2,p)]
    B=[[L(p,q)^int(p==q and bit(2,p)) for q in W] for p in O]
    C=[[L(p,q) for q in M] for p in W]
    return P,[(A,len(R)+len(H)),(B,len(W)),(C,len(M))]
def excludes(O,H):
    P,tests=matrices(O,H)
    return all(rank(T)==n for T,n in tests)
def show(O,H):
    P,tests=matrices(O,H)
    print('O',O,'H',H,'P',P,'ranks',[(rank(T),n) for T,n in tests])
    for T,n in tests:print(' '.join(''.join(map(str,row)) for row in T) if n else 'vacuous')
    assert excludes(O,H)
if __name__=='__main__':
    show([5,29,109,349,3851,3931],[541])
    show([3,11,157],[])
    show([5,13,61],[])
    show([3,37,71,157,173],[])
