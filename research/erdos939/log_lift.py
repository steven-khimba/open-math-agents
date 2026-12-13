"""Linear constraints from coset intersections. No restriction on the support size."""
from fermat_lift import aux,L
from functools import lru_cache
from collections import Counter
import sys
@lru_cache(maxsize=256)
def group(r,l):
    assert (L*r)%(l-1)==0
    for b in range(2,l):
        g=pow(b,(l-1)//r,l)
        if g!=1:break
    D={};u=1
    for j in range(r):
        D[u]=j;u=u*g%l
    assert u==1 and len(D)==r
    return D
def insert(H,v,r):
    v=[x%r for x in v]
    for i,x in enumerate(v[:-1]):
        x=v[i]
        if x==0:continue
        if i not in H:
            z=pow(x,-1,r)
            H[i]=[(a*z)%r for a in v]
            return True
        v=[(a-x*b)%r for a,b in zip(v,H[i])]
    return not v[-1]
def constraints(P,G,S,E,h,trace=None):
    r=P[h];n=len(P)
    assert r>7 and L%r and len(E)==len(G)==n
    # F_r at the two remaining terms.
    co=[(0,1,-1)[(j-G[h])%3]*((pow(p,r-1,r*r)-1)//r) if j!=G[h] else 0 for p,j in zip(P,G)]
    lhs=[L*a%r for a in co]
    rhs=-sum(a*b for a,b in zip(co,E))%r
    H={}
    assert insert(H,lhs+[rhs],r)
    tests=[]
    for l in reversed(aux(r)):
        if l in P:continue
        D=group(r,l)
        Z=list(S)
        for p,g,e in zip(P,G,E):Z[g]=Z[g]*pow(p,e,l)%l
        # After division by the last monomial, U*x + V*y + 1 = 0.
        a=-Z[0]*pow(Z[1],-1,l)%l;b=-Z[2]*pow(Z[1],-1,l)%l
        pairs=[(i,D[y]) for x,i in D.items() if (y:=(a*x+b)%l) in D]
        if trace is not None:trace.append((l,len(pairs)))
        if not pairs:return 'empty'
        d=[D[pow(p,L,l)] for p in P]
        A=[(1,0,-1)[g]*v for g,v in zip(G,d)]
        B=[(0,1,-1)[g]*v for g,v in zip(G,d)]
        if len(pairs)==1:
            i,j=pairs[0]
            if not insert(H,A+[i],r) or not insert(H,B+[j],r):return 'linear'
        else:tests.append((len(pairs),l,A,B,pairs))
    def possible(H,t):
        if t==len(tests):return True
        _,l,A,B,pairs=tests[t]
        for i,j in pairs:
            K=H.copy()
            if insert(K,A+[i],r) and insert(K,B+[j],r) and possible(K,t+1):return True
        return False
    tests.sort()
    if not possible(H,0):return 'branches'
    return None
def parse(row):
    x=list(map(int,row.split()))
    assert len(x)==14
    return x[:4],x[4:8],[1]+x[8:10],x[10:]
def solve(P,G,S,E):
    for h in sorted(range(1,len(P)),key=lambda i:(E[i]%2520!=1,P[i])):
        if P[h]<=7:continue
        reason=constraints(P,G,S,E,h)
        if reason:return reason
    return 'pending'
if __name__=='__main__':
    C=Counter()
    for line in open(sys.argv[1]):
        reason=solve(*parse(line))
        C[reason]+=1
        if reason=='pending':print(line.strip(),flush=True)
    print(C,file=sys.stderr)
