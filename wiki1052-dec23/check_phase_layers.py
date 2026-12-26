"""Independent integer controls for PhaseLayers.md."""
from math import prod
from collections import Counter
from sympy import primerange, cyclotomic_poly, symbols, totient, factorint, n_order

def v(n):
    assert n
    return (n & -n).bit_length()-1

z = symbols('z')
counts = Counter()
for d in range(1,102,2):
    coeff = list(map(int,cyclotomic_poly(d,z,polys=True).all_coeffs()))
    for p in primerange(3,110):
        for s in range(5):
            x = p**(2**s)
            if d==1 and x%4==3:
                continue
            B = v(x-1 if x%4==1 else x+1)-1
            F = 0
            for c in coeff:
                F = F*(-x)+c
            F = abs(F)//(2 if d==1 else 1)
            D = factorint(d)
            A = int(max(D)) if x%4==3 and len(D)==1 else 1
            L = B+v(int(totient(d)))
            assert v(F-A)==L
            counts['exact']+=1
            if F.bit_length()>50:
                continue
            M = 2**(s+1)*d
            bad = prod(q**j for q,j in factorint(F).items() if n_order(p,q)!=M)
            assert bad==1 or bad==max(D)
            R = F//bad
            T = L if bad==A else v(max(D)-1)
            assert v(R-1)==T
            assert any(n_order(p,q)==M and v(q-1)<=T for q in factorint(R))
            counts['primitive']+=1
            counts['imprimitive']+=int(bad>1)
print(dict(counts))
