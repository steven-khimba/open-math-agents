from math import gcd,lcm
from collections import Counter
from itertools import combinations
from sympy import primerange,n_order
from fractions import Fraction
from cmath import exp,pi
stats=Counter()
for a,b,c,d in [(2,-2,-2,1),(4,-4,-4,1),(30,-10,-15,3),(6,-2,0,-1),
                (30,-18,0,-5),(90,-42,-60,26)]:
    assert a*d!=b*c and a*b*d
    def P(x,y):
        return a*x*y+b*x+c*y+d
    graphs={}
    for p in primerange(5,310):
        if n_order(2,p)!=p-1 or (a*b*d*(a*d-b*c))%p==0: continue
        h=p-1
        G=[(i,j) for i in range(h) for j in range(h) if P(pow(2,i,p),pow(2,j,p))%p==0]
        assert h-2<=len(G)<=h
        assert len({i for i,j in G})==len({j for i,j in G})==len(G)
        graphs[p]=G
        stats['prime graphs']+=1
        if p<70:
            z=[exp(2j*pi*i/h) for i in range(h)]
            for u in range(h):
                for v in range(h):
                    if u+v:
                        assert abs(sum(z[(u*i+v*j)%h] for i,j in G))<=2*p**.5+3
                        stats['characters']+=1
    for p,q in combinations(graphs,2):
        h,k=p-1,q-1
        g=gcd(h,k)
        A,B=[Counter((i%g,j%g) for i,j in graphs[r]) for r in (p,q)]
        joint=Fraction(sum(A[t]*B[t] for t in A),lcm(h,k)**2)
        independent=Fraction(len(graphs[p])*len(graphs[q]),h*h*k*k)
        assert abs(joint-independent)*h*h*k*k<=(g*g-1)*(2*p**.5+3)*(2*q**.5+3)
        stats['pairs']+=1
        if lcm(h,k)<=300:
            L=lcm(h,k)
            xs=[pow(2,i,p*q) for i in range(L)]
            assert joint==Fraction(sum(P(x,y)%(p*q)==0 for x in xs for y in xs),L*L)
            stats['direct CRT grids']+=1
for B in [25,100,500,2500]:
    for q in primerange(3,B):
        S=sum(gcd(q-1,p-1)**2/p**1.5 for p in range(q+1,B+1))
        assert S<=3*sum(d for d in range(1,q) if (q-1)%d==0)/q**.5
        stats['divisor bounds']+=1
print(dict(stats))
