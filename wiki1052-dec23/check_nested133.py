"""Finite two-cut audit. Enumerate labelled paths on the supplied examples."""
from itertools import combinations
from math import gcd,prod
from fractions import Fraction
from sympy import factorint

def val(x):
    assert x
    return (abs(x)&-abs(x)).bit_length()-1

def sets(xs):
    for k in range(len(xs)+1):
        for c in combinations(sorted(xs),k):
            yield frozenset(c)

def audit(N, observe=None):
    blocks={int(p):int(p**e) for p,e in factorint(N).items()}
    assert prod(x+1 for x in blocks.values())==2*N
    odd=set(blocks)-{2}
    pay={(p,int(q)):int(q**e) for p in odd for q,e in factorint(blocks[p]+1).items() if q!=2}
    def cut(C):
        internal=prod(v for (i,j),v in pay.items() if i in C and j in C)
        V=prod(blocks[i]+1 for i in C)//internal
        U=prod(blocks[i] for i in C)//internal
        assert V>U and V%2==0 and U%2==1
        return V,U,V-U
    def path(seq):
        return [pay[i,j] for i,j in zip(seq,seq[1:])]
    def compose(seq):
        edge=path(seq)
        I,M,B=1,1,0
        for i,p in enumerate(seq[1:-1]):
            u,c=blocks[p]//edge[i],(blocks[p]+1)//edge[i+1]
            I,M,B=I*u,M*c,u*B+M
        assert I*edge[0]+B==M*edge[-1]
        assert B%2==1 and M%2==0
        return I,M,B
    def paths(seq):
        for p,q in pay:
            if p==seq[-1] and q not in seq[1:]:
                if len(seq)>=2:
                    yield seq+(q,)
                if q!=seq[0]:
                    yield from paths(seq+(q,))
    routes=[seq for start in odd for seq in paths((start,))]
    counts=[0,0,0,0]
    best=None
    equal=zero=0
    for top in routes:
        mids=set(top[1:-1])
        for low in routes:
            if low[-1] not in mids:
                continue
            out=set(low[1:-1])
            if out.intersection(top):
                continue
            y=path(low)[-1]
            mark=top.index(low[-1])
            I,M,B=compose(top)
            assert I%y==0
            J,A,G=compose(low)
            tail,m,S=compose(top[mark-1:])
            Q=tail*path(top)[mark-1]
            assert Q%y==0
            for extra in sets(odd-set(top)-out):
                C=extra|{top[0],top[-1]}
                V,U,T=cut(C)
                z,r=path(top)[0],path(top)[-1]
                H=V//z
                t=H*M-(U//r)*I
                assert t>0 and t%2 and t*r-I*T==H*B
                required=C|mids|{low[0]}
                for ext in sets(odd-required-out):
                    D=required|ext
                    O,Nin,R=cut(D)
                    L=O//path(low)[0]
                    b=L*A-(Nin//y)*J
                    c=J*R
                    assert b>0 and b%2 and b*y-c==L*G
                    assert val(L)>=val(m*H)
                    counts[0]+=1
                    strict=val(L)>val(m*H)
                    counts[1]+=int(strict)
                    counts[2]+=int(strict and mark>1)
                    if mark>1 or D!=C|mids:
                        assert strict
                    last=None
                    for degree in range(1,13):
                        frac=Fraction(Q,y**degree)
                        n,d=frac.numerator,frac.denominator
                        F=t*n*y**degree-m*(I//y)*T*d*y+t*S*d
                        result=t*n*c**degree-m*(I//y)*T*d*c*b**(degree-1)+t*S*d*b**degree
                        assert F==m*d*H*B and (result-b**degree*F)%L==0
                        common=gcd(L,F)
                        assert result%common==0
                        scaled=Fraction(result,d*b**degree)
                        if last is not None:
                            assert scaled<last
                        last=scaled
                        if strict or degree%2==0:
                            assert result and val(result)==val(m*H)
                        else:
                            assert result==0 or val(result)>val(m*H)
                        if observe is not None:
                            observe(top,low,strict,V,U,T,H,I,M,B,t,Q,m,S,O,Nin,R,L,J,A,G,b,c,y,degree,n,d,result,common)
                        if not strict:
                            equal+=1
                            zero+=int(result==0)
                        if strict:
                            assert result and val(result)==val(m*H)
                            assert abs(result)>=common
                            counts[3]+=1
                            ratio=Fraction(abs(result),common)
                            example=(ratio,top,low,sorted(C),sorted(D),degree,F,result,L,common)
                            if best is None or example<best:
                                best=example
    print(N,'pairs',counts[0],'strict',counts[1],'strict with prefix',counts[2],'degree tests',counts[3])
    if equal:
        print("equal valuation degree tests",equal,"zero evaluations",zero)
    if best:
        print('minimum ratio, paths, cores, degree, F, evaluation, L, gcd:',best)
if __name__=="__main__":
    for n in (6,60,90,87360,146361946186458562560000):
        audit(n)
