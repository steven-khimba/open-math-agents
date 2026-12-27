"""Check formal identities and budgets. Does not verify cut or limiting arguments."""
from sympy import symbols, expand, cancel, binomial, Poly
from itertools import product
m,i,B,T,F,Y,X=symbols('m i B T F Y X')
N=(m*(F*Y-i*T)-B*F)/(i*B)
assert cancel(F*(m*Y-B)/i-m*T-B*N)==0
a=symbols('a')
assert expand(18+8+(1-a)-(27-a))==0
assert expand(18-2*(8+1-a)-2*a)==0
print('Lower affine elimination and merge heights passed')
A,B,W,U,L,s=symbols('A B W U L s')
for n in (5,31):
    even=sum(binomial(n,j)*A**j*B**(n-j)*U**(j//2) for j in range(0,n+1,2))
    odd=sum(binomial(n,j)*A**j*B**(n-j)*U**(j//2) for j in range(1,n+1,2))
    assert expand((even+W*odd).subs(U,W**2)-(A*W+B)**n)==0
    assert expand(even**2-U*odd**2-(B**2-A**2*U)**n)==0
    assert Poly(odd,U).LC()==A**n
print('Odd coefficient and conjugate products passed')
V,H=symbols('V H')
assert cancel((H*V*X)**27-H**27*(V**27/X**4)*X**31)==0
for v,t,b in product([0,1],repeat=3):
    assert abs(-1+t-27*v)<=28
    assert abs(t-4*v)<=4
    assert abs(27*b-5*(-1+t))<=32
    assert abs(-1+t-31*v)<=32
    assert abs(27*b-4*(-1+t))<=31
print('Same-prime exponents and linear cost bounds passed')
costP=3+2
costU=3*9*costP+2
def norm_cost(l,s,n):
    return 2*l+2*s+4*n+costU*n
assert costU==137
assert 2*(28+1)+2+costU==197
assert norm_cost(27*6,32,5)==1093
assert norm_cost(27*33,27+31,31)==6269
print('Three polynomial costs passed: 197, 1093, 6269')
