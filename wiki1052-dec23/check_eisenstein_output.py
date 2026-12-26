from sympy import primerange,factorint
if not __debug__: raise RuntimeError
def mersenne(q): return q&(q+1)==0
tests=single=forced=0
for r in primerange(3,60):
    Q=(pow(2,r-1,r*r)-1)//r
    for p in range(3,501,2):
        if (p+1)%r==0: continue
        F=(p**r+1)//(p+1)
        if F.bit_length()>110: break
        E=factorint(F)
        # Compare the product of symbols at primes over q with the predicted root.
        z=0
        for q,f in E.items():
            assert (q-1)%(2*r)==0
            value=pow(2,(q-1)//r,q)
            powers={pow(-p,i,q):i for i in range(r)}
            z+=f*powers[value]
        assert (z-Q*(pow(2,-1,r)-pow(p+1,-1,r)))%r==0,(r,p,z,Q,E)
        tests+=1
        if Q and (p-1)%r:
            forced+=1
            assert any(f%r and pow(2,(q-1)//r,q)!=1 for q,f in E.items())
            if all(mersenne(q) for q in E):
                q=2**r-1
                assert q in E
                a=next(j for j in range(1,r) if (p+2**j)%q==0)
                assert (a*(p-1)-4*E[q]*(p+1))%r==0
                single+=1
print(tests,'symbol identities,',forced,'forced witnesses,',single,'all-Mersenne cases')
layers=0
for r in primerange(3,14):
    for p in range(3,80,2):
        if p%r in (1,r-1): continue
        for j in range(2,6):
            x=p**(r**(j-1))
            F=(x**r+1)//(x+1)
            if F.bit_length()>105: break
            Q=factorint(F)
            assert all((q-1)%(2*r**j)==0 for q in Q)
            assert any(f%r and pow(2,(q-1)//r,q)!=1 and not mersenne(q) for q,f in Q.items())
            layers+=1
print(layers,'higher prime-power layers')
from sympy import divisors,mobius
tests=hits=0
for d in range(15,110,2):
    if len(factorint(d))<2: continue
    for p in range(3,60,2):
        C={}
        for f in divisors(d):
            C[f]=(p**f+1)//__import__('math').prod(C[g] for g in C if f%g==0)
        if C[d].bit_length()>105: break
        E=factorint(C[d])
        for r,j in factorint(d).items():
            m=d//r**j
            if (pow(p,m,r)+1)%r==0: continue
            Q=(pow(2,r-1,r*r)-1)//r
            rhs=sum(int(mobius(m//s))*s*Q*(pow(2,-1,r)-pow(pow(p,s,r)+1,-1,r)) for s in divisors(m))%r
            x=p**(d//r)
            lhs=0
            for q,f in E.items():
                powers={pow(-x,i,q):i for i in range(r)}
                lhs+=f*powers[pow(2,(q-1)//r,q)]
            assert (m*lhs-rhs)%r==0,(d,p,r,E)
            tests+=1
            if rhs and ((2**r-2)%(2*r**j) or (2**r-1) not in E):
                assert any(not mersenne(q) and pow(2,(q-1)//r,q)!=1 for q in E)
                hits+=1
print(tests,'mixed identities,',hits,'non-Mersenne witness checks')
