"""Finite-field test of possible degree-23 polynomial witnesses."""
from math import comb
from itertools import combinations_with_replacement
p=23
# Roots of P_23 are sqrt(2)*cos((2k+1)pi/46). Sum over roots divided by 23.
M=[0 if j%2 else comb(j,j//2)*pow(2,-j//2,p)%p for j in range(p)]
def mul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]=(v[i+j]+x*y)%p
    return v
def power(a,n):
    r=[1]
    for _ in range(n):r=mul(r,a)
    return r
def works(h):
    return all(sum(x*y for x,y in zip(h,M[j:]))%p==0 for j in range(24-len(h)))
def search():
    for a,b in combinations_with_replacement([1,3,5,7],2):
        r,s=[1+max(d,(23-3*d)//2) for d in (a,b)]
        ans=[]
        for i in range(p):
            for j in range(p):
                if i==j: continue
                if works(mul(power([-i,1],r),power([-j,1],s))):ans.append((i,j))
        if a==b:
            for u in range(p):
                for v in range(p):
                    if pow((u*u-4*v)%p,11,p)==22 and works(power([v,u,1],r)):ans.append(('quad',u,v))
        print('two centres',a,b,len(ans))
        assert not ans or a==b==1
    for d in range(4,16,2):
        r=1+max(d,23-3*d//2)
        roots=[i for i in range(p) if works(power([-i,1],r))]
        print('one centre',d,roots)
        assert set(roots)<={5,18}
        if d==10:assert not roots
    from tail import polynomial
    co=polynomial(23)
    modulus=p**3
    for z in [5,-5]:
        c=[sum(u*comb(2*i+1,23-j)*z**(2*i+1-23+j) for i,u in enumerate(co)
               if 2*i+1>=23-j)*pow(co[-1],-1,modulus)%modulus for j in range(p)]
        assert all(v%p==0 for v in c[1:])
        assert all(v%(p*p)==0 for v in c[12:])
        b=(6*c[22]-c[11]**2)*pow(9,-1,modulus)%modulus
        print('shift',z,'degree 22 coefficients mod p^3',c[22],b)
        assert c[22] and b
if __name__=='__main__':search()

if __name__=='__main__':
    from tail import P
    assert (P(23,5)**2-2)%23**4==23**3
    print('P23(5)^2-2 has valuation 3')
