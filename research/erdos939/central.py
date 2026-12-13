"""Rigorous bounds for L(E_d,1), using exact PARI conductor, sign and coefficients."""
from fractions import Fraction as F
from math import factorial,isqrt
from subprocess import check_output
import ast,sys
S=10**22
def ceil(x):return -((-x)//1)
def atan_inv(n,k):
    return sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k))
def expneg(x,k):
    return sum((-x)**i/factorial(i) for i in range(k))
def interval(N):
    # Machin's formula and alternating series bounds
    lo=16*atan_inv(5,20)-4*atan_inv(239,7)
    hi=16*atan_inv(5,21)-4*atan_inv(239,6)
    r=isqrt(N*S*S)
    a=2*lo*S/(r+1);b=2*hi*S/r
    assert 0<a<b<1
    return (S*expneg(b,10))//1,ceil(S*expneg(a,11))
def central(d):
    assert isinstance(d,int) and d!=0
    code=f'E=ellinit([0,0,0,{d},0]);N=ellglobalred(E)[1];print([N,ellrootno(E)]);print(ellan(E,5*sqrtint(N)))\n'
    meta,seq=check_output(['gp','-fq'],input=code,text=True).splitlines()
    N,sign=ast.literal_eval(meta)
    assert sign==1
    coeff=ast.literal_eval(seq)
    K=5*isqrt(N)
    assert len(coeff)==K and coeff[0]==1
    l,u=interval(N)
    assert 0<l<u<S
    low=high=0
    L=U=S
    for n,c in enumerate(coeff,1):
        assert isinstance(c,int) and abs(c)<=n*n
        L=L*l//S;U=-((-U*u)//S)
        low+=min(c*L,c*U)//n
        high+=-((-max(c*L,c*U))//n)
    # sum_{n>K} n t^n = t^K [K t/(1-t) + t/(1-t)^2]
    tail=ceil(U*(F(K*u,S-u)+F(u*S,(S-u)**2)))
    lower=2*(low-tail);upper=2*(high+tail)
    print('d',d,'N',N,'sign',sign,'terms',K,'scale',S,'t bounds',l,u,
          'twice tail <=',2*tail,'central bounds',lower,upper)
    return F(lower,S),F(upper,S)
if __name__=='__main__':
    for arg in sys.argv[1:] or ['257']:
        lo,hi=central(int(arg))
        assert lo>0
        print('positive',lo,hi)
