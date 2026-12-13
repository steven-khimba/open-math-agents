"""Small exact checks for the positive series and the next exponent inequality."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod


def check(a,U,D,t):
    f=U*prod(d*2**u-1 for d,u in zip(D,t))-1
    w=f//gcd(f,2**a+1)
    z=w*(2**a+1)//f
    m=min(t)
    h=a+sum(t)//2
    coeff={}
    for v in product(*(range(1,h//u+1) for u in t)):
        k=sum(u*i for u,i in zip(t,v))
        if k>h:continue
        c=sum(F(prod(comb(i-1,l-1) for i in v),U**l) for l in range(1,min(v)+1))
        c/=prod(d**i for d,i in zip(D,v))
        coeff[k]=coeff.get(k,0)+c
    reach={sum(t)}
    for k in range(sum(t),h+max(t)+1):
        if k in reach:reach.update(k+u for u in t)
    assert set(coeff)=={k for k in reach if k<=h}
    cases=0
    for b in range(h-a+1):
        y=a+b
        nxt=min(k for k in reach if k>y)
        den=2**b*U**(y//m)*prod(d**(y//u) for d,u in zip(D,t))
        partial=w*sum((c*F(2)**(a-k) for k,c in coeff.items() if k<=y),F(0))
        assert (partial*den).denominator==1
        assert z-partial>=F(1,den)
        rem=(z-partial-F(w,f))/w
        assert 0<rem and rem**m <= F(2)**(a*m-(m-1)*nxt)
        if f>2*w*den:
            assert 2**((m-1)*nxt) <= (2*w*den*2**a)**m
            cases+=1
    return cases


if __name__=='__main__':
    tested=active=multi=0
    for t in ((2,),(3,),(5,),(7,),(2,3),(3,5),(5,7),(2,3,5),(3,3,4)):
        for U in (2,4,6):
            for D in product((1,3),repeat=len(t)):
                for a in range(2,31):
                    c=check(a,U,D,t)
                    tested+=1
                    active+=c
                    if len(t)>1:multi+=c
    print(tested,active,multi)
