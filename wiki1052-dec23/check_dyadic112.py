"""Full-core identity and height margins, conditional on limiting path hypotheses."""
from sympy import symbols, expand, Rational
A,m,F,B,S,Q,V,T,I,H=symbols('A m F B S Q V T I H')
eta=A*m*F-B*S*Q
assert expand(T*F-V*eta-Q*(B*V*S-I*H*F/Q)-F*(T+I*H-A*m*V))==0
p,j,q,w,t,L,z,l=symbols('p j q w t L z l')
for x,y in [(j+q+w-t,q+w-p),(p+q-L-t,q-L-j),(p+j-t,0)]:
    assert expand(x+t-p-j-y)==0
print('Core identity and three scaled tail bounds passed')
D=t-w-j
assert expand((j-l-z)-(-w-D)-(t-w)-(w-l-z))==0
assert expand((-l-D)-(j-l-z)-(z-t/2)-(w-t/2))==0
assert Rational(1,4)/16==Rational(1,64)
print('Two short truncation margins and rescaling passed')
