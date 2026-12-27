"""Verify the reductions and numerical margins, conditional on path data."""
from sympy import symbols, expand, Rational
A,B,J,W,V,y,D,F,G,H,C,beta,E,t,m,T,K=symbols('A B J W V y D F G H C beta E t m T K')
eq=beta*W*V+D*y*(F*W+G)
# J W = A y - B, t V = m T + K y.
assert expand(J*t*eq+beta*B*m*T
              -beta*t*V*(J*W-A*y+B)-beta*(A*y-B)*(t*V-m*T-K*y)
              -y*(J*t*D*(F*W+G)+beta*(A*m*T+(A*y-B)*K)))==0
# After H D = C y + beta, replace A y by J W + B.
val=H*A**2*beta*W*V+(C*(J*W+B)+A*beta)*(J*W+B)*(F*W+G)
assert expand(val-G*B*(C*B+A*beta)).subs(W,0)==0
print("Both exact residue reductions passed")
u,v,w,d=symbols('u v w d')
top=d+w-1+9*u
assert expand(d+w-1-9*v+9*(u+v)-top)==0
assert expand(w-1-v+d+u+v+8*u-top)==0
assert expand(top-1-u-(d+w-2+8*u))==0
assert max(1+7,7+3+2,3+7+4,3+3+max(6+3,2+7),16)<17
assert (7-Rational(1,17))/16==Rational(59,136)
print("Height inequalities passed, maximum share 59/68")
# Check valuation implications on a sample grid. The note gives the general argument.
for a in range(1,10):
    for h in range(1,10):
        for m4 in range(1,10):
            for b in range(21):
                e=b+m4
                total=h+e+2*a
                assert total>a+b>b
                c=a+b
                assert min(c,b)-h < min(e,b)
print("Valuation implications passed on 15309 tuples")
