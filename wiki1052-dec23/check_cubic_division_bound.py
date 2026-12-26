"""Both divisions on factor pairs, including nonprimitive ones."""
from sympy import divisors
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

counts=Counter()
for a in range(1,51):
    for V in (1,2,3,5,7,9,15):
        F=V*(2**a+1)
        for X in divisors(F):
            R=F//X
            for q in divisors(X+1):
                if q<3 or q%2==0: continue
                c=(X+1)//q
                for t in range(1,((q+1)&-(q+1)).bit_length()):
                    b=(q+1)>>t
                    assert (c*q-1)*R==F
                    counts["cases"]+=1
                    if 3*t>a: counts["3t>a"]+=1
                    if 10*t>3*a: counts["10t>3a"]+=1
                    for d in (2,3):
                        r,s=max(a-d*t,0),max(d*t-a,0)
                        C=V<<r
                        W=(V*b**d)<<s
                        Z=C+W
                        M,rem=divmod((R*b**d<<s)+Z,q)
                        assert rem==0 and M>0
                        if d==2:
                            N=c*M-C
                            assert N>0 and N*q==c*Z+M+2*C
                            assert (N*W+M*M+N*M)%2**min(r,t)==0
                            continue
                        N=c*M-C*(q+3)
                        assert N>0 and N*q==c*Z+M+3*C
                        D,E=c*N-C,M*N-C*Z
                        assert min(D,E)>0
                        assert D*q==c*c*Z+3*C*c+3*C+N
                        assert E*q==M*M+3*C*M+Z*(3*C+N)
                        K=(C*C*(W*W+2*E+3*N*W+3*N*N)
                           +C*(2*W*E+3*N*E+3*W*N*N+N**3)
                           +E*E+W*N**3+E*N*N)
                        assert E*N*N*(q+1)==C**4+C**3*(2*W+3*N)+K
                        assert K>0 and K%2**min(t,3*r)==0
                        assert D*N*N*(q+1)==(C+D)**2*Z+3*C*N*(C+D)+3*C*N*N+N**3+D*N*N
                        assert E*(M*q-Z)==M**3+3*C*M*M+3*C*Z*M+C*Z*Z
                        if t>=r:
                            den=1<<max(t-3*r,0)
                            z=(C**3*den)>>t
                            P=(K*den)>>t
                            G=2*z*W+P
                            U=3*z*N+G
                            assert b*E*N*N*den==z*C+U
                            assert (U**2+W*b*b*N**7*den**2+b*N**4*U*den)%(1<<r)==0
                            assert (b*b*E**4*den**2+W*(3*z*U+G*b*E*N*den)+b*E**2*U*den)%(1<<r)==0
                            if r: counts["positive r final divisions"]+=1
print(dict(counts))
