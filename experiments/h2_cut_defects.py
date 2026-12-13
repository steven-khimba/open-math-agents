"""Audit adjacent cuts and their odd modulus over all subset transitions."""
from itertools import combinations
from math import prod
from sympy import factorint


def check(n):
    rows = {p:p**e for p,e in factorint(n).items()}
    assert prod(x+1 for x in rows.values()) == 2*n
    odd = sorted(set(rows)-{2})
    t = {p:((rows[p]+1)&-(rows[p]+1)).bit_length()-1 for p in odd}
    edges = {(p,q):q**e for p,x in rows.items() for q,e in factorint(x+1).items()
             if q!=2}
    cuts = {}
    for size in range(1,len(odd)+1):
        for subset in combinations(odd,size):
            low = frozenset(subset)
            s = sum(t[p] for p in low)-1
            F = prod(w for (p,q),w in edges.items() if p in low and q not in low)
            O = prod(w for (p,q),w in edges.items() if p not in low and q in low)
            d = O-(F<<s)
            assert d>0
            cuts[low] = s,F,O,d
    count = clean = 0
    for low,(s,F,O,d) in cuts.items():
        for v in set(odd)-low:
            T,G,P,f = cuts[low|{v}]
            B = prod(edges.get((p,v),1) for p in low)
            D = prod(edges.get((v,p),1) for p in low)
            W = (rows[v]+1)//(D<<t[v])
            A,C = W*d,B*f
            R = (A<<t[v])-C
            assert R*D == O and R*rows[v] == B*P and G*B == F*W
            k,j = divmod(s,t[v])
            assert ((F*C**k<<j)+d*A**k)%R == 0
            assert (F*C**(k+1)+(d*A**(k+1)<<(t[v]-j)))%R == 0
            M = max(F,G,d,f)
            assert 2**(t[v]**2) <= 2**(4*t[v])*M**(4*s+6*t[v])
            if d==f==1 and B==W==1:
                assert 2**(t[v]-1)<=F+1
                if F==1:
                    assert t[v] in (1,2)
                    assert rows[v] == ((1<<T)+1)//R
                    clean += 1
            count += 1
    print(n,count,clean)


for n in (6,60,90,87360,146361946186458562560000):
    check(n)
