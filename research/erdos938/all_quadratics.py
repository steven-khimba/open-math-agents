"""Cross-check the centred quadratic identities with exact arithmetic."""
from fractions import Fraction as F
from math import comb, factorial
from tail import polynomial, quotient, evaluate

def rising(a,n):
    p=F(1)
    for i in range(n):
        p*=a+i
    return p

def coefficient(k,j):
    # [w^k] 2 (4w)^j (1-w) (1+w)^(-5/2-2j)
    def term(n):
        return (-1)**n*rising(F(5,2)+2*j,n)/factorial(n) if n>=0 else F(0)
    return 2*4**j*(term(k-j)-term(k-j-1))

def v2(n):
    assert n
    return (n & -n).bit_length()-1

def check(n):
    r=(n-1)//2
    for j,c in enumerate(polynomial(n)):
        residual=c*F((2*j+1)*comb(2*j,j),4**j)
        # [z^j] n L_r(z-1), from the shifted Rodrigues formula
        assert residual==n*(-1)**(r-j)*F(comb(r,j)*comb(r+j,j),2**j)
    if n%4==1:
        return
    k=(n-3)//4
    q=quotient(n)
    assert len(q)==2*k+1
    for j in range(2*k+1):
        a=sum(comb(i,j)*q[i] for i in range(j,2*k+1))
        if j%2:
            assert a==0
            continue
        j=j//2
        assert a==coefficient(k,j)
        val=v2(a.numerator)-v2(a.denominator)
        assert val >= 1+2*j-(k-j)-v2(factorial(k-j))
        if not j:
            assert val==1-k-v2(factorial(k))
    A=evaluate(q,5)
    assert v2(A.numerator)-v2(A.denominator)==1-k-v2(factorial(k))
    return 9+2*(1-k-v2(factorial(k)))

if __name__=='__main__':
    candidates=[]
    for n in range(3,204,2):
        v=check(n)
        if v is not None and v>=0:
            candidates.append((n,v))
    assert candidates==[(3,11),(7,9),(11,5),(15,3)]
    print('Residual identity checked for odd degrees 3 through 203')
    print('Quotient and valuation checked for 4k+3, k=0 through 50')
    print('Integral candidates and valuations:', candidates)
