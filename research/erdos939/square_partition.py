"""Recover square classes when all exceptional valuations are 2 mod 4 at primes 1 mod 4."""
from quartic_rows import bit,qbit,prime,rank
from parity_columns import odd
from math import gcd
from collections import Counter
def mv(A,x):return [sum(a*b for a,b in zip(row,x))%2 for row in A]
def solve(A,y):
    n=len(y);M=[r+[b] for r,b in zip(A,y)]
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None:return None
        M[i],M[k]=M[k],M[i]
        for j in range(n):
            if j!=i and M[j][i]:M[j]=[a^b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
def data(H):
    assert all(p%4==1 and prime(p) for p in H)
    Q=sorted(p for p in H if p%8==5)
    J=sorted(set(H)-set(Q))
    V=Q+J;h=len(Q)
    L=[[0 if p==q else bit(q,p) for q in V] for p in V]
    for i,row in enumerate(L):row[i]=sum(row)%2
    K=[r[h:] for r in L[h:]]
    return Q,J,L,K
def excludes_odd(H):
    Q,J,L,K=data(H)
    for i,p in enumerate(J):K[i][i]^=qbit(2,p)
    return rank(K)==len(J)
def systems(H):
    Q,J,L,K=data(H)
    d=[int(p in Q) for p in Q+J]
    D=[[int(i==j)*v for j in range(len(d))] for i,v in enumerate(d)]
    block=[[x^y for x,y in zip(l,r)]+r for l,r in zip(L,D)]+[r+l for l,r in zip(L,D)]
    return Q,J,L,K,block
def recover(H):
    Q,J,L,K,block=systems(H)
    h=len(Q)
    if rank(K)<len(J):return 'singular'
    def extend(x):
        return x+solve(K,mv([row[:h] for row in L[h:]],x))
    options=[]
    for mask in range(1,1<<h):
        t=extend([(mask>>i)&1 for i in range(h)])
        s=extend(mv(L,t)[:h])
        if any(mv(block,s+t)) or any(a*b for a,b in zip(s,t)):continue
        i,j=sum(s[:h]),sum(t[:h])
        assert i>=2 and j>=2 and i%2==j%2==0 and i+j<h
        groups=[set(),set(),set()]
        for p,x,y in zip(Q+J,s,t):groups[0 if x else 1 if y else 2].add(p)
        options.append(groups)
    return options
def check(u,v,k,counts):
    x=u*u+(1<<k)*v*v
    y=abs(u*u-(1<<k)*v*v)
    A,B,C=map(lambda z:set(odd(z)),(x,y,u*v))
    H=A|B|C
    if any(p%4!=1 for p in H):return
    Q,J,L,K,block=systems(H)
    if k%2:
        assert not Q or not ((A|B)&set(Q))
        for i,p in enumerate(J):K[i][i]^=qbit(2,p)
        for Z in (A,B):
            assert not any(mv(K,[int(p in Z) for p in J]))
        assert not excludes_odd(H),(u,v,k,H)
        counts['odd']+=1
    else:
        t=k//2
        assert t>=2 and u*u>2**k*v*v
        S,T=(A,B) if t%2 else (B,A)
        assert not any(mv(block,[int(p in Z) for Z in (S,T) for p in Q+J]))
        answer=recover(H)
        if answer=='singular':counts['singular']+=1;return
        assert ([A,B,C] if t%2 else [B,A,C]) in answer,(u,v,k,A,B,C,answer)
        counts['included']+=1
if __name__=='__main__':
    counts=Counter()
    for u in range(1,801,2):
        for v in range(1,151,2):
            if gcd(u,v)!=1:continue
            for k in range(2,10):check(u,v,k,counts)
    print(counts)
    H={5,2389,13,101,109}
    print('path',recover(H),excludes_odd(H))
    H={3413,5,37,181,109}
    print('cycle',len(recover(H)),'partitions')
