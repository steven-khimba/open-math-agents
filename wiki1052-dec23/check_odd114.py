"""Check the elimination and valuation arithmetic, not the limiting reductions."""
from sympy import symbols, expand, cancel
P,c,u,v,m,Z,b=symbols('P c u v m Z b')
D=(u*P**9+v)/m
D0=(u*c**9+v)/m
assert cancel(D-D0-u*(P-c)*sum(P**(8-i)*c**i for i in range(9))/m)==0
W,T,Tp,T0,T1,B,M,S,k,a0=symbols('W T Tp T0 T1 B M S k a0')
N=(T1*W-m*T0)/B
r=(k*N*T+M*W*a0*S)/Tp
r0=-T*k*m*T0/(Tp*B)
assert cancel(r-r0-W*(k*T1*T/B+M*a0*S)/Tp)==0
w=symbols('w',positive=True)
assert expand(18*(8/w+1)-(8+w)*(18/w))==0
print('Long and short differences and exact power balance passed')
for j in range(1,11):
    modulus=2**(j+1)
    for x in range(1,modulus,2):
        for y in (x+modulus,x+3*modulus):
            assert (y**9-x**9)%modulus==0
            assert (1+(y**9-x**9)//(2**j))%2==1
    assert (1+((1+2**j)**9-1)//(2**j))%2==0
print('Binary margin and loss of parity without the extra bit checked for j=1..10')
