"""Known primitive solutions of the underlying quartics that fail 4-fullness."""
from variable_cusp import *
for p,c,v,primes in [
 (257,1,(4,1,1),[2477,4241,5197]),
 (337,1,(4,1,3),[5521,6217,6733]),
 (29,13,(2,1,1),[347,463,811,2087,2203,2551,293])]:
    t=1,-p,c
    assert sum(a*x**4 for a,x in zip(t,v))==0
    for q in primes:assert v in allimages(t,q)
    for i,(l,j,s) in enumerate([(0,0,-1),(1,1,1)]+([(0,1,1)] if c==13 else [])):
        a,b,h=rotations(t)[i];x,y,z=rotations(v)[i]
        d=a*b*h*h
        G,T=generators(d)
        X,Y=G[l]
        P=plus((X,s*Y),T[j],d)
        assert P==(-a*h*Fraction(x,y)**2,-a*h*h*x*z*z/Fraction(y**3))
        for q in primes:assert reduction(P,q)==project((a,b,h),(x,y,z),q)
        Q=plus(P,P,d)
        assert reduction(plus(Q,Q,d),p) not in [None,(0,0)]
    print(t,v,'all reductions verified, fails forced cusp at',p)
