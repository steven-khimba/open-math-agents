"""Verify adjacent identities and the two gcd savings using exact integers."""
from collections import Counter
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import ast
from sympy import factorint
known=ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x,ast.Assign) and x.targets[0].id=='known'))
stats=Counter()
@lru_cache(None)
def rad(x):
    return prod(factorint(x))

def check(I,D,M,N,K,K1,D2,A,A1,U,U1):
    R=D*(M+N-1)-I+K*K1*D2
    assert 0<R<=4*D*N*K*K1*D2
    for label,G,x,y,linear in [
        ('MN',gcd(M,N),D*M*N,I*(M+N),M+N),
        ('IM',gcd(I,M),N*(D*M-I),I*M,D*M-I),
        ('IN',gcd(I,N),M*(D*N-I),I*N,D*N-I)]:
        assert x==y+R and x>y>0
        assert linear%G==0 and R%G==0 and x%G==0
        common=gcd(x,y)
        assert common%G==0
        primitive=rad(x//common)*rad(y//common)*rad(R//common)
        assert primitive*common*G<=rad(I*U*U1)*D*A*A1*linear*R
        stats['triples']+=1
        stats[label]+=G>1
        stats['additional gcd']+=common>G

for e in known:
    X={p:p**i for p,i in e.items()}
    edge={}
    for p,x in X.items():
        w=x+1
        for q in e:
            d=1
            while w%q==0:
                w//=q
                d*=q
            if d>1:edge[p,q]=d
        assert w==1
    order=sorted(set(e)-{2},key=X.get)
    for mask in range(1,1<<len(order)):
        rows=[p for j,p in enumerate(order) if mask>>j&1]
        cuts=[]
        for i,v in enumerate(rows):
            S=set(rows[i:])
            I=prod(x for (p,q),x in edge.items() if p not in S and q in S)
            L=prod(x for (p,q),x in edge.items() if p in S and q not in S)
            J=prod(x for (p,q),x in edge.items() if p not in S and q==v)
            U=prod(x for (p,q),x in edge.items() if p==v and q in S)
            M=X[v]+1
            A=M//U
            cuts.append((I,L-I,M,A*J,A,U))
        for i in range(len(rows)-2):
            I,D,M,K,A,U=cuts[i]
            I1,D1,N,K1,A1,U1=cuts[i+1]
            D2=cuts[i+2][1]
            check(I,D,M,N,K,K1,D2,A,A1,U,U1)
            assert gcd(I1,U1)<=gcd(I,N)*gcd(M,N)
            stats['reused upward']+=gcd(I1,U1)>1
            stats['removed column']+=K>A
# The known cases rarely reuse an upward target. Use partial odd-power lists
# with externally supplied powers, cancelling all available forward copies.
for q in (3,5,7,11,13):
    for a in range(1,5):
        for b in range(a,6):
            for A in (2,4,6):
                M,N=A*q**a,A*q**b
                if M==N:continue
                Y=q**(a+b+2)
                I=(M-1)*(N-1)*q**2
                D=A*A*(Y+1)-I
                K=(M-1)*A
                K1=(N-1)*A
                check(I,D,M,N,K,K1,1,A,A,q**a,q**b)
                assert gcd(I,q**a)>1
                stats['synthetic repeated targets']+=1
print(dict(stats))
