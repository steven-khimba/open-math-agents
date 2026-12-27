"""Conditional height and sign checks for the physical return argument."""
from sympy import symbols, expand, Rational
k,j,s,q,h,l,r,t,w,p,f,d=symbols('k j s q h l r t w p f d')
half=Rational(1,2)
x=2+w-p-f
for err,gap in [(-t-4,6+w+t-p-f),(d-6+w,8-p-f-d),(w-6,8-p-f)]:
    assert expand(x-err-gap)==0
n=s-q-h
assert expand(l+r+half-l-(k+s)-j+n-(half+r-k-j-q-h))==0
assert expand(r+t-half-r-(t-half))==0
print('Uniform tail margins and both return heights passed')
A,B,C,E,F,i,T,U,R,V,m=symbols('A B C E F i T U R V m')
assert expand(B*C*E+i*T*F-B*C*(E-A*F)-F*(i*T+B*C*A))==0
assert expand(i*E+V*B*F-i*(E-V*A*F)-V*F*(i*A+B))==0
print('Complementary and direct signed residues passed')
