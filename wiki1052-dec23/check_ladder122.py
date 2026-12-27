"""Check the affine substitution and valuation alternatives, not path exhaustion."""
from sympy import symbols, expand, Poly
Y,a,b,c,d=symbols('Y a b c d',positive=True)
R=a+b*Y
S=c+d*Y*R
assert expand(S.subs(Y,-a/b))==c
assert Poly(Y*R*S,Y).LC()==b**2*d
for m in range(1,65):
    for n in range(1,65):
        first=(-m,-m)
        second=(-n,-m-n)
        assert first[1]!=2*(first[1]-first[0])
        joint=first[1]+second[1]
        assert joint not in (4*(first[1]-first[0]),2*(second[1]-second[0]))
print('Return root, leading coefficient and 4096 positive binary valuation pairs passed')
