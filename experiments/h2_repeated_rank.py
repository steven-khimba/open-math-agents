"""Exact carry rank and successor replacement checks for odd repeated rows."""
from fractions import Fraction
from math import prod
from sympy import Matrix, Poly, factorint, primerange, symbols


def check(p,e,Q):
    X = p**e
    Q = sorted(Q)
    t = [((q+1)&-(q+1)).bit_length()-1 for q in Q]
    D = [(q+1)>>v for q,v in zip(Q,t)]
    w = (X+1)//prod(Q)
    A = [i for i,q in enumerate(Q) if (p+1)%q == 0]
    B = [i for i in range(len(Q)) if i not in A]
    U = (p+1)//prod(Q[i] for i in A)
    V = w//U
    assert U*V == w
    z = symbols('z:'+str(len(Q)))
    y = U*prod(D[i]*z[i]-1 for i in A)-1
    C = sum((-y)**j for j in range(e))
    P = Poly(C-V*prod(D[i]*z[i]-1 for i in B),*z)
    terms = sorted((sum(b*v for b,v in zip(mask,t)),mask,int(c)) for mask,c in P.terms())
    norm = sum(abs(c) for _,_,c in terms)
    assert norm <= e*(1+U*prod(1+D[i] for i in A))**(e-1)+V*prod(1+D[i] for i in B)
    h = norm.bit_length()-1
    rows = []
    total = 0
    for j,(s,mask,c) in enumerate(terms):
        total += c<<s
        if j+1 == len(terms) or terms[j+1][0]-s>h:
            assert total == 0
        else:
            rows.append([a-b for a,b in zip(mask,terms[j+1][1])])
    assert Matrix(rows).rank() == len(Q)
    for j,q in enumerate(Q):
        Y = w*prod(Q[:j])*prod(r+1 for r in Q[j:])
        assert 0 < Fraction(Y-X,Y) <= Fraction(len(Q)+1,q)
        rad = prod(factorint(X*Y))
        assert (2*p*w*prod(Q[:j])*prod(D))%rad == 0
    return bool(A),bool(B)


if __name__ == '__main__':
    counts = {}
    for p in primerange(3, 100):
        for e in (3,5,7):
            Q = sorted(set(factorint(p**e+1))-{2})
            for chosen in (Q,Q[:1],Q[-1:]):
                if chosen:
                    key = check(p,e,chosen)
                    counts[key] = counts.get(key,0)+1
    print(counts)
