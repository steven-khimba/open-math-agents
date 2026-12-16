"""Exact comparisons of both sets of Laurent residues with the recurrences."""
from fractions import Fraction as Q
from math import comb
from tail import polynomial

def check(n):
    r=(n-1)//2
    for i,c in enumerate(polynomial(n)):
        for b in range(i+1):
            a=i-b
            # Coefficients of z^b. Exponent of h is determined by the index.
            def residue(derivative, j):
                power=2*b+3-j
                return Q(c*(2*i+1 if derivative else 1)*comb(2*i+1-derivative,power)
                         *(2*b+1)*comb(2*b,b),n*4**b)
            g=(-1)**(r-i)*2**i*comb(r+i,2*i)*comb(2*i,2*a)*Q(comb(2*b,b),4**b)
            assert residue(0,2)==g
            assert residue(0,1)==g*Q(a,b+1)
            ci=(-1)**(r-i)*Q(comb(r,i)*comb(r+i,i),2**i)
            factor=Q(4**a,comb(2*a,a))
            assert g==ci*factor*comb(i,a)**2
            if a:
                assert residue(0,1)==ci*factor*comb(i,a)*comb(i,a-1)
            assert residue(1,2)==2*a*g
            assert residue(1,3)==(2*b+1)*g
            if b:
                # The derivative in z takes z^b to b*z^(b-1).
                assert Q(c*(2*i+1)*comb(2*i,2*b)*(2*b-1)*comb(2*b-2,b-1),
                         n*4**(b-1))==2*b*g
    return (r+1)*(r+2)//2

if __name__=='__main__':
    total=sum(check(n) for n in range(3,204,2))
    print('Checked both Laurent expansions and coefficient transformations')
    print('Odd degrees 3 to 203,',total,'coefficient pairs')
