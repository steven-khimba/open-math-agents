"""Odd power forests with partial packets, arbitrary depth and two roots."""
from fractions import Fraction
from math import prod
from sympy import factorint, Matrix, Poly, symbols


def check(p,e,depth,inflate):
    C = (p**e+1)//(p+1)
    X,t,I,O,parent = [],[],[],[],[]
    seen = {p}
    def grow(source,n,h):
        d = 1
        for q,b in factorint(n).items():
            if q == 2:
                continue
            if h == 0 or q in seen or len(X) >= 6:
                d *= q**b
                continue
            seen.add(q)
            i = len(X)
            parent.append(source)
            I.append(q if inflate and i == 0 else 1)
            x = q**b * I[i]
            X.append(x)
            t.append(((x+1)&-(x+1)).bit_length()-1)
            O.append(None)
            O[i] = grow(i,x+1,h-1)
        return d
    u,v = grow(-2,p+1,depth),grow(-1,C,depth)
    m = len(X)
    t.append(((p+1)&-(p+1)).bit_length()-1)
    z = symbols('z:'+str(m+1))
    def forest(j):
        return prod((O[i]*z[i]*forest(i)-1)/I[i] for i in range(m) if parent[i]==j)
    y = u*z[m]*forest(-2)-1
    P = Poly(prod(I)**e*(sum((-y)**j for j in range(e))-v*forest(-1)),*z)
    assert P.domain.is_ZZ
    terms = sorted((sum(b*s for b,s in zip(a,t)),a,int(c)) for a,c in P.terms())
    norm = sum(abs(c) for _,_,c in terms)
    h = norm.bit_length()-1
    rows = []
    total = 0
    for j,(s,a,c) in enumerate(terms):
        total += c<<s
        if j+1==len(terms) or terms[j+1][0]-s>h:
            assert total == 0
        else:
            rows.append([b-d for b,d in zip(a,terms[j+1][1])])
    assert Matrix(rows).rank() == m+1
    for threshold in X+[p**e]:
        active = {-1,-2}
        boundary = []
        ratio = Fraction(p**e+1,p**e)
        for i,x in enumerate(X):
            if parent[i] in active:
                if x>=threshold:
                    active.add(i)
                    ratio *= Fraction(x+1,x)
                else:
                    boundary.append(x)
        assert 0 < 1-1/ratio <= Fraction(m+1,min(threshold,p**e))
        rad = prod(factorint(ratio.numerator*ratio.denominator))
        assert (2*p*u*v*prod(O)*prod(I)*prod(boundary))%rad == 0
    return m, max([0]+[int(j>=0) for j in parent]), any(i>1 for i in I)


if __name__ == '__main__':
    tests = [check(p,e,d,i) for p in (3,5,7,11,13,17,19,23,29,31)
             for e in (3,5) for d in (1,3) for i in (False,True)]
    print(len(tests),'forests, max size',max(m for m,_,_ in tests),
          'nested',sum(n for _,n,_ in tests),'partial',sum(b for _,_,b in tests))
