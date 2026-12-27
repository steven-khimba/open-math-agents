"""Exact algebra and linear margins in Consecutive83. Limit arguments excluded."""
from sympy import symbols, expand, cancel, Rational as F
def eq(a,b):
    assert expand(a-b)==0
x,w,p,j,z,g,b,t,l=symbols('x w p j z g b t l')
e=x-2*w
r=2-x-w-t
eq(w-(b-p-g+z+x-2),4-b-j+j-z+p-w+g-2-e)
eq(g-x-w-l-t,r+g-2-l)
eq(1-p-t,(w+e-p)+r+2*w-1)
print("Output budget and prefix separation margins passed")
i,m,T,J,B,N=symbols('i m T J B N')
W=(m*T+B*N)/J
assert cancel((i*W+B)/m-i*B*N/(m*J)-i*T/J-B/m)==0
Y,A4,A8,C4,C8,H=symbols('Y A4 A8 C4 C8 H')
D=A8*H/A4
assert cancel(A8*H*Y*(Y-C4)/A4+C8-(D*Y**2-D*C4*Y+C8))==0
print("Matched path elimination and quadratic comparison passed")
a,ap,b1,bp,h,k,d4,d8=symbols('a ap b1 bp h k d4 d8')
r=ap+bp+h+k
eq(26-r+2+ap+h,28-bp-k)
eq(ap-a+h-r-13*a,-bp-k-14*a)
eq(-bp-k-7*b1+7*(b1-2*a),-bp-k-14*a)
eq(d8+a+(a+d4)+r-a,d4+d8+r+a)
eq(-bp-k-14*a-2+bp+k+7*b1+7*(e+a)+r+13*a,7*b1+6*a+r+7*e-2)
eq(15*e-(7*b1+6*a+r+7*e),8*(e-r)+7*(bp-b1)+6*(ap-a)+ap+7*(h+k))
assert F(2,15)/16==F(1,120)
assert (2-F(2,15))/3/16==F(7,180)
print("Power heights, denominator budget and both rescalings passed")
